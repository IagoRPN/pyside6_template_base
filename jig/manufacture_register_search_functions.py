import json
import threading
import time
from datetime import datetime
import os
import traceback
from turtle import tilt
from unittest import result
from app.section_functions import *
from app.serialJigFunctions import *
from jig.cmd_functions import *
from app.qt_core import *
from jig.jig_functions import *
from app.serialPrinterFunctions import serial_printer_worker
from GL_Factory_Interface_Design.widgets.ui_jig_info_card import Ui_jigInfoCard
from GL_Factory_Interface_Design.widgets.ui_test_result_card import Ui_testResultCard
from GL_Factory_Interface_Design.widgets.ui_jig_test_card import Ui_jigTestCard

class TestResultCardComponent(QWidget, Ui_testResultCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class JigTestCardComponent(QWidget, Ui_jigTestCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)        


class ManufactureRegisterSearchManager(QObject):
    _instance = None
    plot_requested = Signal(object, object)  # ch1_values, ch2_values

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        if getattr(self, "_initialized", False):
            return
        self._initialized = True
        self.is_running = False
        self.timer_thread_ref = None
        self.ch1_values = []
        self.ch2_values = []
        self.ui = None
        self.current_test = None
        self.is_active = False
        self.jiga_id_reference = None
        self.timeout_qtimer = None
        self.timer_qtimer = None
        self.total_retries = 3
        self.retry_count = 0
        self.timeout_counter = 0
        self.entered_device_id = 0
        self.timer_pause = False

        self.awaiting_event = threading.Event()
        self.awaiting_event.clear()
        self.test_finished_thread = None

        self.plot_requested.connect(lambda ch1, ch2: self.plot(ch1, ch2))

        self.section_test_data = {
            "bootloader": "",
            "firmware_test": "",
            "firmware_release": "",
            "commander_version": "",
            "jlink_version": "",
            "segger_reference": "",
            "jig_id_reference": "",
            "model": "",
            "partnumber": "",
        }

        self.dut_test_data = {
            "status": None,
            "program_test": [None] * self.total_retries,
            "unique_id": [None] * self.total_retries,
            "unique_id_value": [None] * self.total_retries,
            "dut_id": [None] * self.total_retries,
            "mag_switch": [None] * self.total_retries,
            "tilt": [None] * self.total_retries,
            "ch1_freq": [None] * self.total_retries,
            "ch2_freq": [None] * self.total_retries,
            "ch1": [None] * self.total_retries,
            "ch1_min": [None] * self.total_retries,
            "ch1_max": [None] * self.total_retries,
            "ch2": [None] * self.total_retries,
            "ch2_min": [None] * self.total_retries,
            "ch2_max": [None] * self.total_retries,
            "pulses": [None] * self.total_retries,
            "noload3v": [None] * self.total_retries,
            "load3v": [None] * self.total_retries,
            "ch1_values": [None] * self.total_retries,
            "ch2_values": [None] * self.total_retries,
            "transmitting_current": [None] * self.total_retries,
            "sleep_current": [None] * self.total_retries,
            "rssi_max": [None] * self.total_retries,
            "rssi_mean": [None] * self.total_retries,
            "whitelabel": [None] * self.total_retries,
            "whitelabel_value": [None] * self.total_retries,
            "device_type": [None] * self.total_retries,
            "use_case": [None] * self.total_retries,
            "program_release": [None] * self.total_retries,
            "partial_test_time": 0
        }

        self.parameters = {
            "mag_switch": None,
            "pulses_min": None,
            "pulses_max": None,
            "rssi_max": None,
            "rssi_min": None,
            "transmitting_current_min": None,
            "transmitting_current_max": None,
            "sleep_current_min": None,
            "sleep_current_max": None,
            "feed3v_min": None,
            "feed3v_max": None,
            "tilt_min": None,
            "tilt_max": None,
            "ch_min": None,
            "ch_max": None,
            "freq_min": None,
            "freq_max": None
        }

    # UI setter
    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.parent = parent
            self.ui = parent.ui

            self.page = self.parent.page_search

            if not self.page.layout():
                self.ui.page_layout = QVBoxLayout(self.page)
                self.ui.page_layout.setContentsMargins(5,5,5,5)
                self.ui.page_layout.setSpacing(5)
                self.page.setLayout(self.ui.page_layout)

            self.ui.config_frame = QFrame()
            self.ui.config_frame_layout = QVBoxLayout(self.ui.config_frame)
            self.ui.config_frame_layout.setContentsMargins(0,0,0,0)
            self.ui.config_frame_layout.setSpacing(0)

            self.ui.card_input = TestResultCardComponent()
            self.ui.config_frame_layout.addWidget(self.ui.card_input)

            self.ui.card_input.frame_top.setVisible(False)
            self.ui.card_input.framePulsesGraphic.setVisible(False)

            self.ui.test_frame = QFrame()
            self.ui.test_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            self.ui.test_frame_layout = QVBoxLayout(self.ui.test_frame)
            self.ui.test_frame_layout.setContentsMargins(0,10,0,10)
            self.ui.test_frame_layout.setSpacing(0)

            self.ui.cardJigTest = JigTestCardComponent()
            self.ui.test_frame_layout.addWidget(self.ui.cardJigTest)

            self.ui.frame_register = QFrame()
            self.ui.frame_register.setStyleSheet("background-color: rgb(50, 50, 50); border: 1px solid rgb(200, 200, 200); border-radius: 5px;")
            self.ui.frame_register_layout = QVBoxLayout(self.ui.frame_register)
            self.ui.frame_register_layout.setContentsMargins(5,5,5,5)
            self.ui.frame_register_layout.setSpacing(0)
            self.ui.card_register = QTextEdit()
            self.ui.frame_register_layout.addWidget(self.ui.card_register)

            self.ui.frame_result = QFrame()
            self.ui.frame_result.setStyleSheet("background-color: rgb(50, 50, 50); border: 1px solid rgb(200, 200, 200); border-radius: 5px;")
            self.ui.frame_result_layout = QVBoxLayout(self.ui.frame_result)
            self.ui.frame_result_layout.setContentsMargins(5,5,5,5)
            self.ui.frame_result_layout.setSpacing(0)
            self.ui.card_register_result = QTextEdit()
            self.ui.frame_result_layout.addWidget(self.ui.card_register_result)

            self.ui.main_frame = QFrame()
            self.ui.main_frame_layout = QHBoxLayout(self.ui.main_frame)
            self.ui.main_frame_layout.setContentsMargins(0,0,0,0)
            self.ui.main_frame_layout.setSpacing(10)
            self.ui.main_frame_layout.addWidget(self.ui.frame_register)
            self.ui.main_frame_layout.addWidget(self.ui.frame_result)

            # Create a scroll area and add test_frame to it
            self.ui.test_scroll_area = QScrollArea(self.page)
            self.ui.test_scroll_area.setWidgetResizable(True)
            self.ui.test_scroll_area.setWidget(self.ui.test_frame)
            self.ui.test_scroll_area.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

            # Add the scroll area to page_1's layout
            self.page.layout().addWidget(self.ui.config_frame)
            self.page.layout().addWidget(self.ui.main_frame)
            self.page.layout().addWidget(self.ui.test_scroll_area)

            self.ui.test_scroll_area.setVisible(False)

            # Hide unused frames
            for frame_name in ["frame_61", "frame_62", "frame_63", "frame_64"]:
                frame = self.ui.cardJigTest.findChild(QFrame, frame_name)
                if frame:
                    frame.hide()

            # Card definitions: (attribute, layout, component, frame, margins)
            card_defs = [
                ("card_1", "frame_card_1_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_00"), (0,0,0,0)),
                ("card_2", "frame_card_2_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_01"), (0,0,0,0)),
                ("card_3", "frame_card_3_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_02"), (0,0,0,0)),
                ("card_4", "frame_card_4_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_03"), (0,0,0,0)),
                ("card_5", "frame_card_5_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_04"), (0,0,0,0)),
                ("card_6", "frame_card_6_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_10"), (0,0,0,0)),
                ("card_7", "frame_card_7_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_11"), (0,0,0,0)),
                ("card_8", "frame_card_8_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_12"), (0,0,0,0)),
                ("card_9", "frame_card_9_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_13"), (0,0,0,0)),
                ("card_10", "frame_card_10_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_14"), (0,0,0,0)),
                ("card_11", "frame_card_11_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_20"), (0,0,0,0)),
                ("card_12", "frame_card_12_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_21"), (0,0,0,0)),
                ("card_13", "frame_card_13_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_22"), (0,0,0,0)),
                ("card_14", "frame_card_14_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_23"), (0,0,0,0)),
                ("card_15", "frame_card_15_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_24"), (0,0,0,0)),
                ("card_16", "frame_card_16_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_30"), (0,0,0,0)),
                ("card_17", "frame_card_17_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_31"), (0,0,0,0)),
                ("card_18", "frame_card_18_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_32"), (0,0,0,0)),
                ("card_19", "frame_card_19_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_33"), (0,0,0,0)),
                ("card_20", "frame_card_20_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_34"), (0,0,0,0)),
                ("card_21", "frame_card_21_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_40"), (0,0,0,0)),
                ("card_22", "frame_card_22_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_41"), (0,0,0,0)),
                ("card_23", "frame_card_23_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_42"), (0,0,0,0)),
                ("card_24", "frame_card_24_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_43"), (0,0,0,0)),
                ("card_25", "frame_card_25_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_44"), (0,0,0,0)),
                ("card_26", "frame_card_26_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_50"), (0,0,0,0)),
                ("card_27", "frame_card_27_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_51"), (0,0,0,0)),
                ("card_28", "frame_card_28_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_52"), (0,0,0,0)),
                ("card_29", "frame_card_29_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_53"), (0,0,0,0)),
                ("card_30", "frame_card_30_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_54"), (0,0,0,0)),
                ("card_graphic", "frame_card_graphic_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_60"), (0,0,0,0)),
            ]

            for card_attr, layout_attr, card_cls, frame, margins in card_defs:
                card = card_cls()
                layout = QVBoxLayout()
                layout.setSpacing(0)
                layout.setContentsMargins(*margins)
                layout.addWidget(card)
                frame.setLayout(layout)
                setattr(self, card_attr, card)
                setattr(self, layout_attr, layout)
           
            self.graphicView = self.card_graphic.graphicsViewPulseDebug 
            self.labelCh1 =  self.card_graphic.lblCh1
            self.labelCh2 =  self.card_graphic.lblCh2
            self.labelCh1Min =  self.card_graphic.lblCh1Min
            self.labelCh1Max =  self.card_graphic.lblCh1Max
            self.labelCh2Min =  self.card_graphic.lblCh2Min
            self.labelCh2Max =  self.card_graphic.lblCh2Max

            self.lineEditInput = self.ui.card_input.lineEditInput
            self.lineEditInput.returnPressed.connect(self.last_register_handler)

            self.register_view = self.ui.card_register
            self.result_view = self.ui.card_register_result
            self.debug_message = app_functions_emitter.debug

            self.update_card = jig_functions.update_card
            self.restart_dut = jig_functions.restart_dut
            self.send_data = jig_functions.send_data
            self.parameter_validation = jig_functions.parameter_validation
            self.popup = popup_message_emitter.send
            self.popup_with_response = popup_message_emitter.popup_with_response_handler

            self.get_last_not_null = jig_functions.get_last_not_null

        self.ui.labelPageName.setText("Consulta último registro")
        self.reset_jig_ui()

    def last_register_handler(self):
        device_id = self.lineEditInput.text()

        try:
            int(device_id)
            self.entered_device_id = device_id  
        except ValueError:
            self.debug_message("Invalid Device ID entered.", None)
            self.entered_device_id = 0
            return

        self.lineEditInput.clear()
        self.lineEditInput.setFocus()

        data = manufacture_device_register.get(device_id=device_id)

        if data["rows"] == []:
            self.popup(device_id, self.parent, "Nenhum registro encontrado.")
            return error_handler.NO_REGISTER_FOUND
        
        register = dict(data['rows'][0])
        register.pop('test_result', None)
        self.register_view.setText("Register:\r\n" + json.dumps(register, indent=4, ensure_ascii=False))
        print(f"Register Data for Device ID {device_id}: {register}")

        test_result = data['rows'][0].get('test_result', {})
        if isinstance(test_result, str):
            try:
                test_result = json.loads(test_result)
            except Exception:
                test_result = {}
        self.result_view.setText("Result:\r\n" +  json.dumps(test_result, indent=4, ensure_ascii=False))
        
        id = data['rows'][0].get('id')
        model = data['rows'][0].get('model')
        config_id = data['rows'][0].get('config_id')
        if model == "GL-MDV208" and config_id > 1100:
            self.ui.test_scroll_area.setVisible(True)

            if register.get("is_draft") is True:
                result = "FAIL"
            else:
                result = "PASS"

            self.update_card(self.card_1, f"DRAFT: {register.get("is_draft")}\r\nSUCCESS: {register.get("test_successful")}\r\nSTATUS: {test_result.get("status")}", result)

            result = "PASS"
            self.update_card(self.card_2, f"DISPATCHED\r\n{test_result.get("package_is_ready")}", result)

            result = "PASS"
            tested_at_str = register.get("tested_at")
            dt = datetime.strptime(tested_at_str, "%Y-%m-%dT%H:%M:%S.%fZ")
            tested_at = dt.strftime("%d/%m/%Y %H:%M:%S")
            self.update_card(self.card_3, f"TESTED AT\r\n{tested_at}", result)

            result = "PASS"
            self.update_card(self.card_4, f"TEST TIME\r\nPARTIAL: {test_result.get("partial_test_time")}\r\nTOTAL: {register.get("test_time")}", result)

            result = "PASS"
            self.update_card(self.card_5, f"CONFIG ID\r\n{register.get("config_id")}", result)

            result = "PASS"
            self.update_card(self.card_6, f"PRINT COUNTER\r\n{register.get("print_counter")}", result)

            result = "PASS"
            self.update_card(self.card_7, f"JIGA ID\r\n{test_result.get("jig_id_reference")}", result)

            result = "PASS"
            self.update_card(self.card_8, f"BOOTLOADER\r\n{test_result.get("bootloader")}", result)

            result = "PASS"
            self.update_card(self.card_9, f"FIRMWARE\r\n{test_result.get("firmware_test")}\r\n{test_result.get("firmware_release")}", result)

            result = "PASS"
            self.update_card(self.card_10, f"MODEL\r\n{test_result.get("model")}", result)

            result = "PASS"
            self.update_card(self.card_11, f"PART NUMBER\r\n{test_result.get("partnumber")}", result)

            program_test = self.get_last_not_null("program_test", test_result)
            if program_test != "pass":
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_12, f"PROGRAM TEST\r\n{program_test}", result)

            unique_id = self.get_last_not_null("unique_id", test_result)
            if unique_id is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_13, f"UNIQUE ID\r\n{unique_id}", result)
           
            unique_id_value = self.get_last_not_null("unique_id_value", test_result)
            if unique_id_value is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_14, f"UNIQUE ID VALUE\r\n{unique_id_value}", result)

            dut_id = self.get_last_not_null("dut_id", test_result)
            if dut_id is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_15, f"DUT ID\r\n{dut_id}", result)

            mag_switch = self.get_last_not_null("mag_switch", test_result)
            if mag_switch is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_16, f"MAG SWITCH\r\n{mag_switch}", result)

            tilt = self.get_last_not_null("tilt", test_result)
            if tilt is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_17, f"TILT\r\n{tilt}", result)

            ch1 = self.get_last_not_null("ch1", test_result)
            if ch1 is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_18, f"CH1\r\n{ch1}", result)

            ch2 = self.get_last_not_null("ch2", test_result)
            if ch2 is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_19, f"CH2\r\n{ch2}", result)

            pulses = self.get_last_not_null("pulses", test_result)
            if pulses is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_20, f"PULSES\r\n{pulses}", result)

            noload3v = self.get_last_not_null("noload3v", test_result)
            if noload3v is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_21, f"NO LOAD 3V\r\n{noload3v}", result)

            load3v = self.get_last_not_null("load3v", test_result)
            if load3v is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_22, f"LOAD 3V\r\n{load3v}", result)

            transmitting_current = self.get_last_not_null("transmitting_current", test_result)
            if transmitting_current is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_23, f"TRANSMITTING CURRENT\r\n{transmitting_current}", result)

            sleep_current = self.get_last_not_null("sleep_current", test_result)
            if sleep_current is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_24, f"SLEEP CURRENT\r\n{sleep_current}", result)

            rssi_max = self.get_last_not_null("rssi_max", test_result)
            if rssi_max is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_25, f"RSSI MAX\r\n{rssi_max}", result)

            rssi_mean = self.get_last_not_null("rssi_mean", test_result)
            if rssi_mean is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_26, f"RSSI MEAN\r\n{rssi_mean}", result)

            whitelabel = self.get_last_not_null("whitelabel", test_result)
            if whitelabel is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_27, f"WHITE LABEL\r\n{whitelabel}", result)

            device_type = self.get_last_not_null("device_type", test_result)
            if device_type is None:
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_28, f"DEVICE TYPE\r\n{device_type}", result)

            use_case = self.get_last_not_null("use_case", test_result)
            if use_case is None:
                result = "FAIL" 
            else:
                result = "PASS"
            self.update_card(self.card_29, f"USE CASE\r\n{use_case}", result)

            program_release = self.get_last_not_null("program_release", test_result)
            if program_release != "pass":
                result = "FAIL"
            else:
                result = "PASS"
            self.update_card(self.card_30, f"PROGRAM RELEASE\r\n{program_release}", result)

            ch1_values = self.get_last_not_null("ch1_values", test_result)
            ch2_values = self.get_last_not_null("ch2_values", test_result)
            self.plot(ch1_values, ch2_values)
        else:
            self.ui.test_scroll_area.setVisible(False)


        
        # model_device_id = manufacture_device_register.get_value(device_id=device_id, value="model")
        # if model_device_id != login_manager.login_dict.get("model"):
        #     self.print_message(device_id=device_id, text=dict_message["model_device_id_unmantch"], label=self.labelMessage)
        #     self.debug_message(dict_message["model_device_id_unmantch"], None)
        #     return error_handler.DEVICE_MODEL_NOT_MATCH


    def reset_jig_ui(self):
        try:
            card_label_pairs = [
                (self.card_1, ""),
                (self.card_2, ""),
                (self.card_3, ""),
                (self.card_4, ""),
                (self.card_5, ""),
                (self.card_6, ""),
                (self.card_7, ""),
                (self.card_8, ""),
                (self.card_9, ""),
                (self.card_10, ""),
                (self.card_11, ""),
                (self.card_12, ""),
                (self.card_13, ""),
                (self.card_14, ""),
                (self.card_15, ""),
                (self.card_16, ""),
                (self.card_17, ""),
                (self.card_18, ""),
                (self.card_19, ""),
                (self.card_20, ""),
                (self.card_21, ""),
                (self.card_22, ""),
                (self.card_23, ""),
                (self.card_24, ""),
                (self.card_25, ""),
                (self.card_26, ""),
                (self.card_27, ""),
                (self.card_28, ""),
                (self.card_29, ""),
                (self.card_30, ""),
            ]
            for card, label in card_label_pairs:
                card.frame_input.setVisible(bool(False))
                card.frame_status.setVisible(bool(False))
                card.framePulsesGraphic.setVisible(bool(False))
                self.update_card(card, label, "AWAITING")

            self.card_graphic.frame_input.setVisible(bool(False))
            self.card_graphic.frame_top.setVisible(bool(False))
            self.card_graphic.framePulsesGraphic.setVisible(bool(True))
            
        except Exception as e:
            print(f"Error resetting jig UI: {e}")
            self.debug_message(f"reset_jig_ui: {e}", None)

    # Plotting
    def plot(self, ch1_values, ch2_values):
        if self.ui is None:
            print("UI not set for JigManager.")
            return
        try:
            # Ensure values are lists
            if not isinstance(ch1_values, (list, tuple)):
                try:
                    ch1_values = json.loads(ch1_values)
                except Exception:
                    ch1_values = [ch1_values] if ch1_values is not None else []
            if not isinstance(ch2_values, (list, tuple)):
                try:
                    ch2_values = json.loads(ch2_values)
                except Exception:
                    ch2_values = [ch2_values] if ch2_values is not None else []

            g = self.graphicView
            g.clear()
            if not hasattr(g, '_legend_added'):
                g.addLegend(offset=(1, 1))
                g._legend_added = True
            g.plot(ch1_values, pen='g', name='CH1')
            g.plot(ch2_values, pen='r', name='CH2')

            if ch1_values:
                self.labelCh1.setText(f"CH1: {max(ch1_values) - min(ch1_values)}")
                self.labelCh1Min.setText(f"MIN: {min(ch1_values)}")
                self.labelCh1Max.setText(f"MAX: {max(ch1_values)}")
            else:
                self.labelCh1.setText("CH1: N/A")
                self.labelCh1Min.setText("MIN: N/A")
                self.labelCh1Max.setText("MAX: N/A")
            if ch2_values:
                self.labelCh2.setText(f"CH2: {max(ch2_values) - min(ch2_values)}")
                self.labelCh2Min.setText(f"MIN: {min(ch2_values)}")
                self.labelCh2Max.setText(f"MAX: {max(ch2_values)}")
            else:
                self.labelCh2.setText("CH2: N/A")
                self.labelCh2Min.setText("MIN: N/A")
                self.labelCh2Max.setText("MAX: N/A")
        except Exception as e:
            print("Plot error:", e)
            print(traceback.format_exc())

    # Channel values
    def set_ch1_values(self, val): self.ch1_values.append(val)
    def set_ch2_values(self, val): self.ch2_values.append(val)
    def get_ch1_values(self): return self.ch1_values
    def get_ch2_values(self): return self.ch2_values
    def clear_channel_values(self):
        self.ch1_values.clear()
        self.ch2_values.clear()

# Singleton instance
manufacture_register_search_manager = ManufactureRegisterSearchManager()