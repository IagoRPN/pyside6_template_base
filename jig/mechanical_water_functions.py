import json
import traceback
import threading
import time
from datetime import datetime
import os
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

class JigInfoCardComponent(QWidget, Ui_jigInfoCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)      

class TestResultCardComponent(QWidget, Ui_testResultCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class JigTestCardComponent(QWidget, Ui_jigTestCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)        

class JigMechanicalWaterManagerHandler(QObject):
    _instance = None
    run_test_handler = Signal(str)
    start_timer_requested = Signal()
    stop_timer_requested = Signal()
    stop_timeout_requested = Signal()
    data_received = Signal(str)
    plot_requested = Signal(object, object)  # ch1_values, ch2_values
    line_edit_input_signal = Signal(bool)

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
        self.timeout_qtimer = None
        self.timer_qtimer = None
        self.total_retries = 3
        self.retry_count = 0
        self.timeout_counter = 0
        self.entered_device_id = 0
        self.timer_pause = False
        self.jiga_id_reference = None
        self.config_id  = None
        self.awaiting_input_event = threading.Event()
        self.awaiting_input_event.clear()
        self.test_finished_thread = None
        
        self.run_test_handler.connect(self.test_handler)
        self.start_timer_requested.connect(self.start_timer_thread)
        self.stop_timer_requested.connect(self.stop_timer_thread)
        self.plot_requested.connect(lambda ch1, ch2: self.plot(ch1, ch2))
        self.line_edit_input_signal.connect(self.line_edit_input_handler)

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
            "software_jig_version":"",
            "firmware_version": "",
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
            "id": 0,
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

            self.cmd = cmdFunctionsBLE(self.ui, "EFR32BG21A020F512IM32")
            self.page = self.parent.page_mechanical_water_jig

            if not self.page.layout():
                self.ui.page_layout = QVBoxLayout(self.page)
                self.ui.page_layout.setContentsMargins(5,5,5,5)
                self.ui.page_layout.setSpacing(0)
                self.page.setLayout(self.ui.page_layout)

            self.ui.config_frame = QFrame()
            self.ui.config_frame_layout = QVBoxLayout(self.ui.config_frame)
            self.ui.config_frame_layout.setContentsMargins(5,5,5,5)
            self.ui.config_frame_layout.setSpacing(5)

            self.ui.card_jig_info = JigInfoCardComponent()
            self.ui.card_result_test = TestResultCardComponent()
            self.ui.card_result_test.frame_status.setVisible(False)
            self.ui.card_result_test.frame_input.setVisible(False)
            self.ui.card_result_test.framePulsesGraphic.setVisible(False)

            self.ui.config_frame_layout.addWidget(self.ui.card_jig_info)
            self.ui.config_frame_layout.addWidget(self.ui.card_result_test)

            self.ui.test_frame = QFrame()
            self.ui.test_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            self.ui.test_frame_layout = QVBoxLayout(self.ui.test_frame)
            self.ui.test_frame_layout.setContentsMargins(0,10,0,10)
            self.ui.test_frame_layout.setSpacing(0)

            self.ui.cardJigTest = JigTestCardComponent()
            self.ui.test_frame_layout.addWidget(self.ui.cardJigTest)

            # Create a scroll area and add test_frame to it
            self.ui.test_scroll_area = QScrollArea(self.page)
            self.ui.test_scroll_area.setWidgetResizable(True)
            self.ui.test_scroll_area.setWidget(self.ui.test_frame)
            self.ui.test_scroll_area.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

            # Add the scroll area to page_1's layout
            self.page.layout().addWidget(self.ui.config_frame)
            self.page.layout().addWidget(self.ui.test_scroll_area)

            # Hide unused frames
            for frame_name in ["frame_51", "frame_52", "frame_53", "frame_54"]:
                frame = self.ui.cardJigTest.findChild(QFrame, frame_name)
                if frame:
                    frame.hide()

            self.ui.cardJigTest.findChild(QGroupBox, "groupBox_6")

            # Card definitions: (attribute, layout, component, frame, margins)
            card_defs = [
                ("card_program_test_status", "frame_card_program_test_status_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_00"), (0,0,0,0)),
                ("card_program_test_unique_id", "frame_card_program_test_unique_id_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_01"), (0,0,0,0)),
                ("card_program_test_erase", "frame_card_program_test_erase_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_02"), (0,0,0,0)),
                ("card_program_test_bootloader", "frame_card_program_test_bootloader_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_03"), (0,0,0,0)),
                ("card_program_test_flash", "frame_card_program_test_flash_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_04"), (0,0,0,0)),
                ("card_dut_id", "frame_card_dut_id_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_10"), (0,0,0,0)),
                ("card_mag_switch", "frame_card_mag_switch_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_11"), (0,0,0,0)),
                ("card_tilt_sensor", "frame_card_tilt_sensor_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_12"), (0,0,0,0)),
                ("card_freq1", "frame_card_freq1_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_13"), (0,0,0,0)),
                ("card_freq2", "frame_card_freq2_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_14"), (0,0,0,0)),
                ("card_ch1", "frame_card_ch1_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_20"), (0,0,0,0)),
                ("card_ch2", "frame_card_ch2_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_21"), (0,0,0,0)),
                ("card_pulses", "frame_card_pulses_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_22"), (0,0,0,0)),
                ("card_noload3v", "frame_card_noload3v_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_23"), (0,0,0,0)),
                ("card_load3v", "frame_card_load3v_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_24"), (0,0,0,0)),
                ("card_transmitting_current", "frame_card_transmitting_current_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_30"), (0,0,0,0)),
                ("card_sleep_current", "frame_card_sleep_current_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_31"), (0,0,0,0)),
                ("card_rssi", "frame_card_rssi_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_32"), (0,0,0,0)),
                ("card_whitelabel", "frame_card_whitelabel_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_33"), (0,0,0,0)),
                ("card_program_release_erase", "frame_card_program_release_erase_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_40"), (0,0,0,0)),
                ("card_program_release_bootloader", "frame_card_program_release_bootloader_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_41"), (0,0,0,0)),
                ("card_program_release_flash", "frame_card_program_release_flash_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_42"), (0,0,0,0)),
                ("card_program_release_verification", "frame_card_program_release_verification_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_43"), (0,0,0,0)),
                ("card_program_release_lock", "frame_card_program_release_lock_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_44"), (0,0,0,0)),
                ("card_graphic", "frame_card_graphic_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_50"), (0,0,0,0)),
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
           
            self.labelTestTime = self.ui.card_result_test.label_result
            # self.labelTestTime.setStyleSheet("font-size: 20px; font-weight: bold; background-color: green;border-radius: 10px;border: 1px solid black;color: rgb(255,255,255);")

            self.graphicView = self.card_graphic.graphicsViewPulseDebug 
            self.labelCh1 =  self.card_graphic.lblCh1
            self.labelCh2 =  self.card_graphic.lblCh2
            self.labelCh1Min =  self.card_graphic.lblCh1Min
            self.labelCh1Max =  self.card_graphic.lblCh1Max
            self.labelCh2Min =  self.card_graphic.lblCh2Min
            self.labelCh2Max =  self.card_graphic.lblCh2Max

            self.jiga_id_label = self.ui.card_jig_info.labelInfoJiga
            self.btStart = self.ui.card_jig_info.btStartJig
            self.comboBox = self.ui.card_jig_info.comboBoxSegger

            self.btStart.clicked.connect(self.jig_debug)
            self.comboBox.currentIndexChanged.connect(self.segger_reference_changed)

            self.lineEditInput = self.ui.card_result_test.lineEditInput
            self.lineEditInput.returnPressed.connect(self.print_validation)
            
            self.debug_message = app_functions_emitter.debug
            
            self.update_card = jig_functions.update_card
            self.restart_dut = jig_functions.restart_dut
            self.send_data = jig_functions.send_data
            self.parameter_validation = jig_functions.parameter_validation
            self.popup = popup_message_emitter.send
            self.popup_with_response = popup_message_emitter.popup_with_response_handler

            self.get_last_not_null = jig_functions.get_last_not_null

        self.update_card(self.ui.card_result_test, "RESULT", "AWAITING")
        self.jiga_id_label.setText(f"Jig ID: {test_parameter_manager.jig_dict['jig_id_reference']} | Config ID: {test_parameter_manager.get_config_id()}")
        self.ui.labelPageName.setText("Jig de Teste")
        
        # self.ui.debugView.hide()

        try: 
            parameters = test_parameter_manager.get_parameters()
            self.parameters = {
                "mag_switch": parameters.get("mag_switch"),
                "pulses_min": parameters.get("pulses_min"),
                "pulses_max": parameters.get("pulses_max"),
                "rssi_max": parameters.get("rssi_max"),
                "rssi_min": parameters.get("rssi_min"),
                "transmitting_current_min": parameters.get("transmitting_current_min"),
                "transmitting_current_max": parameters.get("transmitting_current_max"),
                "sleep_current_min": parameters.get("sleep_current_min"),
                "sleep_current_max": parameters.get("sleep_current_max"),
                "feed3v_min": parameters.get("feed3v_min"),
                "feed3v_max": parameters.get("feed3v_max"),
                "tilt_min": parameters.get("tilt_min"),
                "tilt_max": parameters.get("tilt_max"),
                "ch_min": parameters.get("ch_min"),
                "ch_max": parameters.get("ch_max"),
                "freq_min": parameters.get("freq_min"),
                "freq_max": parameters.get("freq_max"),
                }
            self.debug_message(f"Jig parameters loaded: {self.parameters}", None)

            result_dict = self.cmd.get_device_info()
            test_parameter_manager.jig_dict["serial_numbers"] = result_dict.get("serial_numbers", [None])
            if hasattr(self.ui.card_jig_info, 'comboBoxSegger'):
                jig_functions.update_combo_box(self.comboBox, test_parameter_manager.jig_dict["serial_numbers"])

            self.section_test_data = {
                "firmware_test": test_parameter_manager.get_firmware_test(),
                "firmware_release": test_parameter_manager.get_firmware_release(),
                "bootloader": test_parameter_manager.get_bootloader(),
                "commander_version": test_parameter_manager.jig_dict["commander_version"],
                "jlink_version": test_parameter_manager.jig_dict["jlink_version"],
                "segger_reference": self.comboBox.currentText(),
                "jig_id_reference": test_parameter_manager.jig_dict["jig_id_reference"],
                "model": login_manager.login_dict.get("model"),
                "partnumber": login_manager.login_dict.get("partnumber"),
                "firmware_version": test_parameter_manager.get_release_version(),
                "software_jig_version": self.parent.version,
                "firmware_jig_version": test_parameter_manager.jig_dict["jig_version"],
            }
            self.debug_message(f"Jig test data initialized: {self.section_test_data}", None)

        except Exception as e:
            self.debug_message(f"Error loading parameters: {e}", None)
            self.parameters = {}

        self.reset_jig_ui()

    def segger_reference_changed(self):
        selected_segger = self.comboBox.currentText()
        # Update segger_reference in section_test_data
        self.section_test_data["segger_reference"] = selected_segger
        self.debug_message(f"Selected Segger: {self.section_test_data['segger_reference']}", None)

    def jig_debug_handler(self, data):
        if self.ui is None:
            print("UI not set for JigManager.")
            return       

        try:
            if isinstance(data, str) and data.strip().startswith("{") and "'" in data:
                data = data.replace("'", '\"')
            json_data = json.loads(data)            

            if json_data.get("test_step") == "status_flash" and self.is_running:
                return

            if not json_data.get("dut_power") and json_data.get("test_step") != "pulse_stream":
                self.debug_message(data, None)
                # view.append(data)
                
            if json_data.get("test_step") == "pulse_stream":
                self.data_received.emit(data)
                self.plot_requested.emit(json_data["ch1"], json_data["ch2"])

            if "test_step" in json_data:
                print(json_data)
                self.run_test_handler.emit(data)

        except Exception as e:
            print(f"JSON decode error: {e}")          
            print(traceback.format_exc())
    
    def jig_debug(self):
        self.send_data("{\"step\":\"status_flash\"}\r\n")
        # self.send_data("{\"step\":\"start_test\"}\r\n")
       

    def reset_jig_ui(self):
        try:
            card_label_pairs = [
                (self.card_program_test_status, "STATUS"),
                (self.card_program_test_unique_id, "UNIQUE ID"),
                (self.card_program_test_erase, "ERASE"),
                (self.card_program_test_bootloader, f"{self.section_test_data['bootloader']}"),
                (self.card_program_test_flash, f"{self.section_test_data['firmware_release']}"),
                (self.card_dut_id, "DUT ID"),
                (self.card_mag_switch, f"MAG SWITCH\r\n({self.parameters.get('mag_switch')})"),
                (self.card_tilt_sensor, f"TILT SENSOR\r\n({self.parameters.get('tilt_min')} ~ {self.parameters.get('tilt_max')})"),
                (self.card_freq1, f"CH1 FREQ\r\n({self.parameters.get('freq_min')} ~ {self.parameters.get('freq_max')})"),
                (self.card_freq2, f"CH2 FREQ\r\n({self.parameters.get('freq_min')} ~ {self.parameters.get('freq_max')})"),
                (self.card_ch1, f"CH1\r\n({self.parameters.get('ch_min')} ~ {self.parameters.get('ch_max')})"),
                (self.card_ch2, f"CH2\r\n({self.parameters.get('ch_min')} ~ {self.parameters.get('ch_max')})"),
                (self.card_pulses, f"PULSES\r\n({self.parameters.get('pulses_min')} ~ {self.parameters.get('pulses_max')})"),
                (self.card_noload3v, f"NOLOAD 3V\r\n({self.parameters.get('feed3v_min')} ~ {self.parameters.get('feed3v_max')} V)"),
                (self.card_load3v, f"LOAD 3V\r\n({self.parameters.get('feed3v_min')} ~ {self.parameters.get('feed3v_max')} V)"),
                (self.card_transmitting_current, f"TRANSMITTING CURRENT\r\n({self.parameters.get('transmitting_current_min') * 1000000} ~ {self.parameters.get('transmitting_current_max') * 1000000} uA)"),
                (self.card_sleep_current, f"SLEEP CURRENT\r\n({self.parameters.get('sleep_current_min') * 1000000} ~ {self.parameters.get('sleep_current_max') * 1000000} uA)"),
                (self.card_rssi, f"RSSI\r\n({self.parameters.get('rssi_min')} ~ {self.parameters.get('rssi_max')})"),
                (self.card_whitelabel, "WHITELABEL"),
                (self.card_program_release_erase, "FLASH ERASE"),
                (self.card_program_release_bootloader, f"{self.section_test_data['bootloader']}"),
                (self.card_program_release_flash, f"{self.section_test_data['firmware_release']}"),
                (self.card_program_release_verification, "FLASH VERIFICATION"),
                (self.card_program_release_lock, "FLASH LOCK"),
                (self.card_graphic, "PULSES GRAPHIC"),
            ]
            for card, label in card_label_pairs:
                card.frame_input.setVisible(bool(False))
                card.frame_status.setVisible(bool(False))
                card.framePulsesGraphic.setVisible(bool(False))
                self.update_card(card, label, "AWAITING")

            self.card_graphic.frame_result.setVisible(bool(False))
            self.card_graphic.framePulsesGraphic.setVisible(bool(True))
            
        except Exception as e:
            print(f"Error resetting jig UI: {e}")
            self.debug_message(f"reset_jig_ui: {e}", None)

    def line_edit_input_handler(self, status: bool):
        self.ui.card_result_test.frame_input.setVisible(bool(status))
        self.lineEditInput.clear()
        self.lineEditInput.setFocus()

    def clear_dut_test_dict(self):
        for key in self.dut_test_data.keys():
            if key == "partial_test_time":
                self.dut_test_data[key] = 0
            if key == "id":
                self.dut_test_data[key] = 0
            elif key == "status":
                self.dut_test_data[key] = None
            else:
                self.dut_test_data[key] = [None] * self.total_retries

    def print_dut_test_dict(self):
        cleaned = remove_none(self.dut_test_data)
        return json.dumps(cleaned)

    def add_dut_test_dict_to_log_file(self):
        folder = os.path.join(local_path(), "data")
        os.makedirs(folder, exist_ok=True)
        file_path = os.path.join(folder, "log.json")
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(self.print_dut_test_dict() + "\n")
        print(f"Saved dut_test_dict to {file_path}")

    # Plotting
    def plot(self, ch1_values, ch2_values):
        if self.ui is None:
            print("UI not set for JigManager.")
            return
        try:
            self.ch1_values.append(ch1_values)
            self.ch2_values.append(ch2_values)
            g = self.graphicView
            g.clear()
            if not hasattr(g, '_legend_added'):
                g.addLegend(offset=(1, 1))
                g._legend_added = True
            g.plot(self.ch1_values, pen='g', name='CH1')
            g.plot(self.ch2_values, pen='r', name='CH2')

            self.labelCh1.setText(f"CH1: {max(self.ch1_values) - min(self.ch1_values)}")
            self.labelCh1Min.setText(f"MIN: {min(self.ch1_values)}")
            self.labelCh1Max.setText(f"MAX: {max(self.ch1_values)}")
            self.labelCh2.setText(f"CH2: {max(self.ch2_values) - min(self.ch2_values)}")
            self.labelCh2Min.setText(f"MIN: {min(self.ch2_values)}")
            self.labelCh2Max.setText(f"MAX: {max(self.ch2_values)}")
        except Exception as e:
            print("Plot error:", e)

    # Channel values
    def set_ch1_values(self, val): self.ch1_values.append(val)
    def set_ch2_values(self, val): self.ch2_values.append(val)
    def get_ch1_values(self): return self.ch1_values
    def get_ch2_values(self): return self.ch2_values
    def clear_channel_values(self):
        self.ch1_values.clear()
        self.ch2_values.clear()

    def test_handler(self, data):
        def worker():
            test_handler_fail = False
    
            json_data = json.loads(data)
            match json_data.get("test_step"):
                case "status_flash":
                    self.reset_jig_ui()
                    self.clear_channel_values()
                    self.graphicView.clear()
                    self.clear_dut_test_dict()

                    self.retry_count = 0
                    self.debug_message(None, "clear")

                    self.update_card(self.ui.card_result_test, "TESTING...", "TESTING")
                    self.awaiting_input_event.clear()
                    self.timeout_counter = 20
                    self.start_timer_requested.emit()
                    self.restart_dut()
                    sleep(0.2)
                    self.send_data("{\"step\":\"program_test\"}\r\n")

                case "program_test":
                    result, unique_id, fail = self.program_test_validation()
                    self.dut_test_data["unique_id"][self.retry_count] = unique_id

                    unique_id_str = str(unique_id).replace(' ', '').lower() if unique_id is not None else ''
                    unique_id_value = None
                    try:
                        # Remove characters at positions 4 to 8 (zero-based) from unique_id_str
                        if len(unique_id_str) >= 16:
                            extracted = unique_id_str[4:6] + unique_id_str[10:16]
                            unique_id_value = int(extracted, 16)
                        else:
                            unique_id_value = None
                    except Exception:
                        unique_id_value = None

                    self.dut_test_data["unique_id_value"][self.retry_count] = unique_id_value
                    self.dut_test_data["program_test"][self.retry_count] = fail

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"Program test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.timeout_counter = 20
                            self.restart_dut()
                            sleep(0.2)            
                            self.send_data("{\"step\":\"status_flash\"}\r\n")
                            sleep(0.2)
                            self.send_data("{\"step\":\"program_test\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0            
                        self.timeout_counter = 10
                        self.restart_dut()
                        sleep(0.2)
                        self.send_data("{\"step\":\"start_test\"}\r\n")
                        self.current_test = self.card_dut_id
                        
                        self.update_card(self.current_test, "DUT ID\r\nTESTING...", "TESTING")

                case "start_test":
                    result, dut_id = self.dut_id_validation(json_data)
                    self.dut_test_data["dut_id"][self.retry_count] = dut_id

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"DUT ID test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.timeout_counter = 10
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_test\"}\r\n")
                            self.current_test = self.card_dut_id
                            self.update_card(self.current_test, f"DUT ID\r\nTESTING {self.retry_count + 1}", "TESTING")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0
                        self.current_test = self.card_mag_switch
                        self.update_card(self.current_test, "MAG SWITCH\r\nTESTING...", "TESTING")
                        self.timeout_counter = 10                        
                        self.send_data("{\"step\":\"start_mag_switch\"}\r\n")

                case "stop_mag_switch":
                    result, mag_switch = self.mag_switch_validation(json_data)
                    self.dut_test_data["mag_switch"][self.retry_count] = mag_switch

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"MAG SWITCH test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.current_test = self.card_mag_switch
                            self.update_card(self.current_test, f"MAG SWITCH\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.timeout_counter = 10
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_mag_switch\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0
                        self.current_test = self.card_tilt_sensor
                        self.update_card(self.current_test, "TILT SENSOR\r\nTESTING...", "TESTING")
                        self.timeout_counter = 10
                        self.send_data("{\"step\":\"start_tilt_sensor\"}\r\n")

                case "stop_tilt_sensor":
                    result, tilt = self.tilt_validation(json_data)
                    self.dut_test_data["tilt"][self.retry_count] = tilt

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"TILT SENSOR test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.current_test = self.card_tilt_sensor
                            self.update_card(self.current_test, f"TILT SENSOR\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.timeout_counter = 10
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_tilt_sensor\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0
                        self.current_test = self.card_freq1
                        self.update_card(self.current_test, "CH1 FREQ\r\nTESTING...", "TESTING")
                        self.current_test = self.card_freq2
                        self.update_card(self.current_test, "CH2 FREQ\r\nTESTING...", "TESTING")
                        self.timeout_counter = 10
                        self.send_data("{\"step\":\"start_frequency\"}\r\n")

                case "stop_frequency":
                    result, ch1_freq, ch2_freq = self.frequency_validation(json_data)
                    self.dut_test_data["ch1_freq"][self.retry_count] = ch1_freq
                    self.dut_test_data["ch2_freq"][self.retry_count] = ch2_freq

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"FREQUENCY test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.current_test = self.card_freq1
                            self.update_card(self.current_test, f"CH1 FREQ\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_freq2
                            self.update_card(self.current_test, f"CH2 FREQ\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.timeout_counter = 10
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_frequency\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0
                        self.current_test = self.card_ch1
                        self.update_card(self.current_test, "CH1\r\nTESTING...", "TESTING")
                        self.current_test = self.card_ch2
                        self.update_card(self.current_test, "CH2\r\nTESTING...", "TESTING")
                        self.current_test = self.card_pulses
                        self.update_card(self.current_test, "PULSES\r\nTESTING...", "TESTING")
                        self.timeout_counter = 20
                        self.send_data("{\"step\":\"start_pulses\",\"turns\":6,\"period_us\":500,\"debug\":1}\r\n")

                case "stop_pulses":
                    result, ch1, ch2, pulses = self.pulse_validation(json_data)
                    self.dut_test_data["ch1"][self.retry_count] = ch1
                    self.dut_test_data["ch1_min"][self.retry_count] = json_data.get("ch1_min")
                    self.dut_test_data["ch1_max"][self.retry_count] = json_data.get("ch1_max")
                    self.dut_test_data["ch2"][self.retry_count] = ch2
                    self.dut_test_data["ch2_min"][self.retry_count] = json_data.get("ch2_min")
                    self.dut_test_data["ch2_max"][self.retry_count] = json_data.get("ch2_max")
                    self.dut_test_data["pulses"][self.retry_count] = pulses
                    self.dut_test_data["ch1_values"][self.retry_count] = str(self.ch1_values)
                    self.dut_test_data["ch2_values"][self.retry_count] = str(self.ch2_values)

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"PULSE test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.clear_channel_values()
                            self.current_test = self.card_ch1
                            self.update_card(self.current_test, f"CH1\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_ch2
                            self.update_card(self.current_test, f"CH2\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_pulses
                            self.update_card(self.current_test, f"PULSES\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.timeout_counter = 20
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_pulses\",\"turns\":6,\"period_us\":500,\"debug\":1}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0
                        self.current_test = self.card_noload3v
                        self.update_card(self.current_test, "NO LOAD 3V\r\nTESTING...", "TESTING")
                        self.current_test = self.card_load3v
                        self.update_card(self.current_test, "LOAD 3V\r\nTESTING...", "TESTING")
                        self.timeout_counter = 10
                        self.send_data("{\"step\":\"start_voltage_reading\"}\r\n")

                case "stop_voltage_reading":
                    result, noload3v, load3v = self.voltage_validation(json_data)
                    self.dut_test_data["noload3v"][self.retry_count] = noload3v
                    self.dut_test_data["load3v"][self.retry_count] = load3v
                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"VOLTAGE READING test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.current_test = self.card_noload3v
                            self.update_card(self.current_test, f"NO LOAD 3V\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_load3v
                            self.update_card(self.current_test, f"LOAD 3V\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.timeout_counter = 10
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_voltage_reading\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0
                        self.current_test = self.card_transmitting_current
                        self.update_card(self.current_test, "TRANSMITTING CURRENT\r\nTESTING...", "TESTING")
                        self.current_test = self.card_sleep_current
                        self.update_card(self.current_test, "SLEEP CURRENT\r\nTESTING...", "TESTING")
                        self.current_test = self.card_rssi
                        self.update_card(self.current_test, "RSSI\r\nTESTING...", "TESTING")
                        self.current_test = self.card_whitelabel
                        self.update_card(self.current_test, "WHITELABEL\r\nTESTING...", "TESTING")
                        self.timeout_counter = 20
                        self.restart_dut()
                        sleep(0.2)
                        self.send_data("{\"step\":\"start_rf\"}\r\n")
                    
                case "stop_rf":
                    result, transmitting_current, sleep_current, rssi, whitelabel, whitelabel_value = self.rf_validation(json_data)
                    self.dut_test_data["device_type"][self.retry_count] = json_data.get("device_type_hex")
                    self.dut_test_data["use_case"][self.retry_count] = json_data.get("use_case_hex")
                    self.dut_test_data["transmitting_current"][self.retry_count] = transmitting_current
                    self.dut_test_data["sleep_current"][self.retry_count] = sleep_current
                    self.dut_test_data["rssi_max"][self.retry_count] = rssi
                    self.dut_test_data["rssi_mean"][self.retry_count] = json_data.get("rssi_mean")
                    self.dut_test_data["whitelabel"][self.retry_count] = whitelabel
                    self.dut_test_data["whitelabel_value"][self.retry_count] = whitelabel_value

                    if result is False:
                        self.retry_count += 1
                        self.debug_message(f"RF test failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.current_test = self.card_transmitting_current
                            self.update_card(self.current_test, f"TRANSMITTING CURRENT\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_sleep_current
                            self.update_card(self.current_test, f"SLEEP CURRENT\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_rssi
                            self.update_card(self.current_test, f"RSSI\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.current_test = self.card_whitelabel
                            self.update_card(self.current_test, f"WHITELABEL\r\nTESTING {self.retry_count + 1}", "TESTING")
                            self.timeout_counter = 20
                            self.restart_dut()
                            sleep(0.2)
                            self.send_data("{\"step\":\"start_rf\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:                  
                        self.retry_count = 0            
                        self.timeout_counter = 20
                        self.restart_dut()
                        sleep(0.2)            
                        self.send_data("{\"step\":\"program_release\"}\r\n")

                case "program_release":
                    program_release_result, fail = self.program_release_validation()
                    self.dut_test_data["program_release"][self.retry_count] = fail

                    if program_release_result is False:
                        self.retry_count += 1
                        self.debug_message(f"Program release failed, retrying... {self.retry_count}", None)
                        if self.retry_count < self.total_retries:
                            self.timeout_counter = 20
                            self.restart_dut()
                            sleep(0.2)            
                            self.send_data("{\"step\":\"status_flash\"}\r\n")
                            sleep(0.2)
                            self.send_data("{\"step\":\"program_release\"}\r\n")
                        else:
                            test_handler_fail = True
                    else:
                        self.retry_count = 0            
                        self.timeout_counter = 60
                        self.dut_test_data["status"] = "pass"
                        self.test_finished_worker()
                case _:
                    pass

            if test_handler_fail is True:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                self.test_finished_worker()

        threading.Thread(target=worker, daemon=True, name=f"{login_manager.login_dict.get("model_raw")}_test_handler_thread").start()

    def print_validation(self):
        device_id = self.lineEditInput.text()

        try:
            int(device_id)
            self.entered_device_id = device_id  
        except ValueError:
            self.debug_message("Invalid Device ID entered.", None)
            self.lineEditInput.clear()
            self.lineEditInput.setFocus()
            self.entered_device_id = 0
            return

        self.line_edit_input_signal.emit(False)
        self.awaiting_input_event.set()

    def program_test_validation(self):
        """
        Runs the program test validation sequence for the device.
        Unlocks chip if needed, gets unique ID, erases and flashes bootloader and test firmware.
        Updates UI cards and returns (True, unique_id, "pass") if successful, or (False, unique_id, error_type) on failure.
        """
        try:
            test_fail = bool(False)
            result = "FAIL"
            self.debug_message(f"{self.section_test_data['bootloader']} | {self.section_test_data['firmware_test']} | {self.section_test_data['firmware_release']}", "cmd")

            self.current_test = self.card_program_test_status
            self.update_card(self.current_test, "STATUS\r\nTESTING...", "TESTING")

            self.current_test = self.card_program_test_unique_id
            self.update_card(self.current_test, "UNIQUE_ID\r\nTESTING...", "TESTING")

            self.current_test = self.card_program_test_erase
            self.update_card(self.current_test, "ERASE\r\nTESTING...", "TESTING")

            self.current_test = self.card_program_test_bootloader
            self.update_card(self.current_test, f"{self.section_test_data['bootloader']}", "TESTING")

            self.current_test = self.card_program_test_flash
            self.update_card(self.current_test, f"{self.section_test_data['firmware_test']}", "TESTING")

            # Get security status
            debug_lock, serial_number = self.cmd.get_security_status_ble(self.section_test_data["segger_reference"])
            if debug_lock == "Enabled":
                # Unlock chip if locked
                status,_ = self.cmd.lock_flash_ble(self.section_test_data["segger_reference"], "disable")
                if status is False:
                    test_fail = True
                else:
                    result = "PASS"

                self.restart_dut()
                sleep(0.2)            
                self.send_data("{\"step\":\"status_flash\"}\r\n")
                sleep(0.2)

                self.current_test = self.card_program_test_status
                self.update_card(self.current_test, "FLASH UNLOCKED", result)
                if test_fail:
                    return False, None, "unlock_fail" 
            elif debug_lock == "Disabled":
                result = "PASS"
                self.current_test = self.card_program_test_status
                self.update_card(self.current_test, "FLASH UNLOCKED", result)
            elif debug_lock is None:
                return False, None, "status_fail" 

            # Get Unique ID
            unique_id = self.cmd.get_unique_id_ble(self.section_test_data["segger_reference"])
            result = "FAIL"
            if unique_id is None or serial_number is None or unique_id not in serial_number:
                test_fail = True
            else:
                result = "PASS"

            self.current_test = self.card_program_test_unique_id
            self.update_card(self.current_test, f"UNIQUE_ID\r\n{unique_id}", result)
            if test_fail:
                return False, unique_id, "id_fail"

            # Erase flash
            result = "FAIL"
            ret,_ = self.cmd.erase_flash_ble(self.section_test_data["segger_reference"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"

            self.current_test = self.card_program_test_erase
            self.update_card(self.current_test, "FLASH ERASE", result)
            if test_fail:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                return False, unique_id, "erase_fail"

            # Flash bootloader              
            result = "FAIL"
            firmware_path = os.path.join(local_path(), "firmware", login_manager.login_dict.get("model"), login_manager.login_dict.get("partnumber"), self.section_test_data["bootloader"])
            ret,_ = self.cmd.write_in_flash_ble(firmware_path, self.section_test_data["segger_reference"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"

            self.current_test = self.card_program_test_bootloader
            self.update_card(self.current_test, f"{self.section_test_data['bootloader']}", result)
            if test_fail:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                return False, unique_id, "bootloader_fail"

            # Flash firmware test    
            result = "FAIL"
            firmware_path = os.path.join(local_path(), "firmware", login_manager.login_dict.get("model"), login_manager.login_dict.get("partnumber"), self.section_test_data["firmware_test"])
            ret,_ = self.cmd.write_in_flash_ble(firmware_path, self.section_test_data["segger_reference"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"

            self.current_test = self.card_program_test_flash
            self.update_card(self.current_test, f"{self.section_test_data['firmware_test']}", result)
            if test_fail:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                return False, unique_id, "test_fail"

            return True, unique_id, "pass"
        except Exception as e:
            self.debug_message(f"PROGRAM TEST validation error: {e}", None)
            return False, "exception_fail"

    def program_release_validation(self):
        """
        Runs the program release validation sequence for the device.
        Erases, flashes bootloader and release firmware, verifies version, and locks debug.
        Updates UI cards and returns (True, "pass") if successful, or (False, error_type) on failure.
        """
        try:
            test_fail = False
            result = "FAIL"

            self.current_test = self.card_program_release_erase
            self.update_card(self.current_test, "ERASE\r\nTESTING", "TESTING")

            self.current_test = self.card_program_release_bootloader
            self.update_card(self.current_test, f"{self.section_test_data['bootloader']}", "TESTING")

            self.current_test = self.card_program_release_flash
            self.update_card(self.current_test, f"{self.section_test_data['firmware_release']}", "TESTING")

            self.current_test = self.card_program_release_verification
            self.update_card(self.current_test, "VERIFICATION\r\nTESTING", "TESTING")

            self.current_test = self.card_program_release_lock
            self.update_card(self.current_test, "LOCK\r\nTESTING", "TESTING")

            # Erase flash
            ret,_ = self.cmd.erase_flash_ble(self.section_test_data["segger_reference"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"

            self.current_test = self.card_program_release_erase
            self.update_card(self.current_test, "FLASH ERASE", result)
            if test_fail:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                return False, "erase_fail"

            # Flash bootloader            
            result = "FAIL"
            firmware_path = os.path.join(local_path(), "firmware", login_manager.login_dict.get("model"), login_manager.login_dict.get("partnumber"), self.section_test_data["bootloader"])
            ret,_ = self.cmd.write_in_flash_ble(firmware_path, self.section_test_data["segger_reference"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"

            self.current_test = self.card_program_release_bootloader
            self.update_card(self.current_test, f"{self.section_test_data['bootloader']}", result)
            if test_fail:
                return False, "bootloader_fail"

            # Flash firmware release            
            result = "FAIL"
            firmware_path = os.path.join(local_path(), "firmware", login_manager.login_dict.get("model"), login_manager.login_dict.get("partnumber"), self.section_test_data["firmware_release"])
            ret,_ = self.cmd.write_in_flash_ble(firmware_path, self.section_test_data["segger_reference"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"
            self.current_test = self.card_program_release_flash
            self.update_card(self.current_test, f"{self.section_test_data['firmware_release']}", result)
            if test_fail:
                return False, "release_fail"

            self.restart_dut()
            sleep(0.2)
            self.send_data("{\"step\":\"status_flash\"}\r\n")
            sleep(0.2)

            # Verify version in flash
            result = "FAIL"
            ret, _ = self.cmd.verify_flash_ble(self.section_test_data["segger_reference"], self.section_test_data["firmware_version"])
            if ret is False:
                test_fail = True
            else:
                result = "PASS"
            self.current_test = self.card_program_release_verification
            self.update_card(self.current_test, "FLASH VERIFICATION", result)
            if test_fail:
                return False, "verify_fail"
            
            # Diasble debug lock
            result = "FAIL"
            status, _ = self.cmd.lock_flash_ble(self.section_test_data["segger_reference"], "enable")
            if status is False:
                test_fail = True
            else:
                result = "PASS"
            self.current_test = self.card_program_release_lock
            self.update_card(self.current_test, "FLASH LOCKED", result)

            if test_fail:
                return False, "lock_fail"
            return True, "pass"
        except Exception as e:
            self.debug_message(f"PROGRAM RELEASE validation error: {e}", None)
            return False, "exception_fail"

    def dut_id_validation(self, data):
        """
        Validates the DUT ID against the last non-null unique_id_value.
        Powers off device and marks test as failed if status is 0.
        Updates the DUT ID card in the UI and returns (True, dut_id) if valid, (False, None) if invalid or error.
        """
        try:
            test_fail = False
            result = "FAIL"

            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None

            dut_id = data.get("dut_id")

            result = "FAIL"
            unique_id_value = self.get_last_not_null("unique_id_value", self.dut_test_data)
            if dut_id == unique_id_value:
                result = "PASS"
            else:
                test_fail = True
            
            self.update_card(self.card_dut_id, f"DUT ID\r\n{dut_id}", result)

            if test_fail:
                return False, None
            return True, dut_id
        except Exception as e:
            self.debug_message(f"DUT ID validation error: {e}", None)
            return False, None

    def mag_switch_validation(self, data):
        """
        Validates the magnetic switch value from the test data.
        Checks if the value matches the configured parameter.
        Powers off device and marks test as failed if status is 0.
        Updates the mag switch card in the UI and returns (True, mag_switch) if valid, (False, None) if invalid or error.
        """
        try:
            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None

            mag_switch_param = self.parameters.get("mag_switch")
            mag_switch = data.get("mag_switch")
           
            test_fail = False
            result = self.parameter_validation(mag_switch, mag_switch_param, mag_switch_param)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_mag_switch, f"MAG SWITCH\r\n{mag_switch}\r\n({mag_switch_param})", result)

            if test_fail:
                return False, None
            return True, mag_switch
        except Exception as e:
            self.debug_message(f"MAG SWITCH validation error: {e}", None)
            return False, None

    def tilt_validation(self, data):
        """
        Validates the tilt sensor value from the test data.
        Checks if the tilt value is within the configured min and max parameters.
        If status is 0, powers off the device and marks the test as failed.
        Updates the tilt card in the UI with the result and returns validation status and tilt value.
        Returns (True, tilt) if valid, (False, tilt) if invalid, or (False, None) on error.
        """
        try:
            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None

            tilt_min = self.parameters.get("tilt_min")
            tilt_max = self.parameters.get("tilt_max")
            tilt = data.get("tilt")

            test_fail = False
            result = self.parameter_validation(tilt, tilt_min, tilt_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_tilt_sensor, f"TILT\r\n{tilt}\r\n({tilt_min} ~ {tilt_max})", result)
            if test_fail:
                return False, tilt
            
            return True, tilt
        except Exception as e:
            self.debug_message(f"TILT validation error: {e}", None)
            return False, None

    def frequency_validation(self, data):
        """
        Validates the frequency values (ch1_freq, ch2_freq) from the test data.
        Checks if both are within the configured min and max parameters.
        Powers off device and marks test as failed if status is 0.
        Updates the frequency cards in the UI and returns (True, ch1_freq, ch2_freq) if valid, (False, ch1_freq, ch2_freq) if invalid or error.
        """
        try:
            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None, None

            freq_min = self.parameters.get("freq_min")
            freq_max = self.parameters.get("freq_max")
            ch1_freq = data.get("ch1_freq")
            ch2_freq = data.get("ch2_freq")

            test_fail = False
            result = self.parameter_validation(ch1_freq, freq_min, freq_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_freq1, f"CH1 FREQ\r\n{ch1_freq}\r\n({freq_min} ~ {freq_max})", result)

            result = self.parameter_validation(ch2_freq, freq_min, freq_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_freq2, f"CH2 FREQ\r\n{ch2_freq}\r\n({freq_min} ~ {freq_max})", result)

            if test_fail:
                return False, ch1_freq, ch2_freq
            return True, ch1_freq, ch2_freq
        except Exception as e:
            self.debug_message(f"FREQUENCY validation error: {e}", None)
            return False, None, None
        
    def pulse_validation(self, data):
        """
        Validates the pulse values (ch1, ch2, pulses) from the test data.
        Checks if all are within the configured min and max parameters.
        Powers off device and marks test as failed if status is 0.
        Updates the pulse cards in the UI and returns (True, ch1, ch2, pulses) if valid, (False, ch1, ch2, pulses) if invalid or error.
        """
        try:
            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None, None, None

            ch_min = self.parameters.get("ch_min")
            ch_max = self.parameters.get("ch_max")
            pulses_min = self.parameters.get("pulses_min")
            pulses_max = self.parameters.get("pulses_max")
            ch1 = data.get("ch1")
            ch2 = data.get("ch2")
            pulses = data.get("pulses")

            test_fail = False
            result = self.parameter_validation(ch1, ch_min, ch_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_ch1, f"CH1\r\n{ch1}\r\n({ch_min} ~ {ch_max})", result)

            result = self.parameter_validation(ch2, ch_min, ch_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_ch2, f"CH2\r\n{ch2}\r\n({ch_min} ~ {ch_max})", result)

            result = self.parameter_validation(pulses, pulses_min, pulses_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_pulses, f"PULSES\r\n{pulses}\r\n({pulses_min} ~ {pulses_max})", result)

            if test_fail:
                return False, ch1, ch2, pulses
            return True, ch1, ch2, pulses
        except Exception as e:
            self.debug_message(f"PULSE validation error: {e}", None)
            return True, None, None, None
        
    def voltage_validation(self, data):
        """
        Validates the voltage readings (noloadfeed3v, loadfeed3v) from the test data.
        Checks if both are within the configured min and max parameters.
        Powers off device and marks test as failed if status is 0.
        Updates the voltage cards in the UI and returns (True, noloadfeed3v, loadfeed3v) if valid, (False, noloadfeed3v, loadfeed3v) if invalid or error.
        """
        try:
            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None, None

            feed3v_min = self.parameters.get("feed3v_min")
            feed3v_max = self.parameters.get("feed3v_max")
            noloadfeed3v = data.get("noloadfeed3v")
            loadfeed3v = data.get("loadfeed3v")

            test_fail = False
            result = self.parameter_validation(noloadfeed3v, feed3v_min, feed3v_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_noload3v, f"NOLOAD3V\r\n{noloadfeed3v} V\r\n({feed3v_min} ~ {feed3v_max} V)", result)

            result = self.parameter_validation(loadfeed3v, feed3v_min, feed3v_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_load3v, f"LOAD3V\r\n{loadfeed3v} V\r\n({feed3v_min} ~ {feed3v_max} V)", result)

            if test_fail:
                return False, noloadfeed3v, loadfeed3v
            return True, noloadfeed3v, loadfeed3v
        except Exception as e:
            self.debug_message(f"VOLTAGE validation error: {e}", None)
            return False, None, None
        
    def rf_validation(self, data):
        """
        Validates RF parameters: transmitting current, sleep current, RSSI, and whitelabel from the test data.
        Checks if all are within the configured min and max parameters.
        Powers off device and marks test as failed if status is 0.
        Updates the RF cards in the UI and returns (True, transmitting_current, sleep_current, rssi, whitelabel, whitelabel_value) if valid, (False, ...) if invalid or error.
        """
        try:
            if data.get("status") == 0:
                self.send_data("{\"cmd\":\"power_off\"}\r\n")
                self.dut_test_data["status"] = "fail"
                return False, None, None, None, None, None

            transmitting_current_min = self.parameters.get("transmitting_current_min")
            transmitting_current_max = self.parameters.get("transmitting_current_max")
            sleep_current_min = self.parameters.get("sleep_current_min")    
            sleep_current_max = self.parameters.get("sleep_current_max")
            rssi_min = self.parameters.get("rssi_min")
            rssi_max = self.parameters.get("rssi_max")
            transmitting_current = data.get("transmitting_current")
            sleep_current = data.get("sleep_current")
            rssi = data.get("rssi_max")
            whitelabel = data.get("whitelabel")

            test_fail = False
            result = "FAIL"
            result = self.parameter_validation(transmitting_current, transmitting_current_min, transmitting_current_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_transmitting_current, f"TRANSMITTING CURRENT\r\n{transmitting_current * 1000000} uA\r\n({transmitting_current_min * 1000000} ~ {transmitting_current_max * 1000000} uA)", result)

            result = self.parameter_validation(sleep_current, sleep_current_min, sleep_current_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_sleep_current, f"SLEEP CURRENT\r\n{sleep_current * 1000000} uA\r\n({sleep_current_min * 1000000} ~ {sleep_current_max * 1000000} uA)", result)

            result = self.parameter_validation(rssi, rssi_min, rssi_max)
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_rssi, f"RSSI\r\n{rssi}\r\n({rssi_min} ~ {rssi_max})", result)

            whitelabel_str = str(whitelabel).replace(' ', '').lower() if whitelabel is not None else ''
            first_4_bytes = whitelabel_str[:8]
            whitelabel_value = None
            try:
                if len(first_4_bytes) == 8:
                    whitelabel_value = int(first_4_bytes, 16)
                else:
                    whitelabel_value = None
            except Exception:
                whitelabel_value = None

            result = self.parameter_validation(whitelabel_value, self.get_last_not_null("dut_id", self.dut_test_data), self.get_last_not_null("dut_id", self.dut_test_data))
            if result == "FAIL":
                test_fail = True
            self.update_card(self.card_whitelabel, f"WHITELABEL\r\n{whitelabel}\r\n{whitelabel_value}", result)

            if test_fail:
                return False, transmitting_current, sleep_current, rssi, whitelabel, whitelabel_value
            return True, transmitting_current, sleep_current, rssi, whitelabel, whitelabel_value
        except Exception as e:
            self.debug_message(f"CURRENT validation error: {e}", None)
            return False, None, None, None, None, None

    def start_timer_thread(self, update_label_callback=None):
        self.is_running = True
        self.dut_test_data["partial_test_time"] = 0

        if self.timer_qtimer:
            self.timer_qtimer.stop()
            self.timer_qtimer.deleteLater()
            self.timer_qtimer = None

        def on_timeout():
            if not self.is_running:
                if self.timer_qtimer:
                    self.timer_qtimer.stop()
                    self.timer_qtimer.deleteLater()
                    self.timer_qtimer = None
                return
            self.dut_test_data["partial_test_time"] += 1

            if self.timer_pause is False:
                self.timeout_counter -= 1

            message = f"Timeout: {self.timeout_counter} seconds | Test Time: {self.dut_test_data['partial_test_time']} seconds"
            if update_label_callback:
                update_label_callback(message)
            else:
                self.labelTestTime.setText(str(message))
            print(f"Timer event: {self.dut_test_data['partial_test_time']} seconds have passed.")

            if self.timeout_counter == 0:
                self.dut_test_data["status"] = "fail"
                if self.test_finished_thread is None or not self.test_finished_thread.is_alive():
                    self.test_finished_worker()
                else:
                    self.line_edit_input_signal.emit(False)
                    self.awaiting_input_event.set()

        self.timer_qtimer = QTimer()
        self.timer_qtimer.timeout.connect(on_timeout)
        self.timer_qtimer.start(1000)  # 1 second interval

    def stop_timer_thread(self):
        status = self.dut_test_data["status"]
        if status is not None:
            self.add_dut_test_dict_to_log_file()
            self.update_card(self.ui.card_result_test, f"{status.upper()} | Server ID: {self.dut_test_data["id"]}", f"{status.upper()}")
            self.debug_message(self.print_dut_test_dict(), None)
            self.clear_dut_test_dict()

        if self.timer_qtimer:
            self.timer_qtimer.stop()
            self.timer_qtimer.deleteLater()
            self.timer_qtimer = None
    
        self.is_running = False

    def test_finished_worker(self):
        def worker():

            dut_test_data = self.dut_test_data.copy()
            dut_test_data.pop("id", None)
            server_dict = {
                "model": login_manager.login_dict.get("model"),
                "external_reference": str(int(time.time())),
                "test_successful": True if self.dut_test_data["status"] == "pass" else False,
                "advertising_whitelabel": self.get_last_not_null("whitelabel", self.dut_test_data),
                "test_result": json.dumps({**remove_none(self.section_test_data), **remove_none(dut_test_data)}),
                "is_draft": True,
                "segger_reference": int(self.section_test_data["segger_reference"]),
                "config_id": test_parameter_manager.get_config_id(),
                "device_id": self.get_last_not_null("dut_id", self.dut_test_data),
                "device_type_hex": self.get_last_not_null("device_type", self.dut_test_data),
                "use_case_hex": self.get_last_not_null("use_case", self.dut_test_data),
                "rssi": self.get_last_not_null("rssi_max", self.dut_test_data),
                "transmit_current": self.get_last_not_null("transmitting_current", self.dut_test_data),
                "sleep_current": self.get_last_not_null("sleep_current", self.dut_test_data),
                "firmware_version": self.section_test_data["firmware_release"],
                "test_firmware_version": self.section_test_data["firmware_test"],
                "tested_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S.0Z"),
                "jiga_id_reference": self.section_test_data["jig_id_reference"],
                "pulse_counter": self.get_last_not_null("pulses", self.dut_test_data),
                "freq_tank_ch1": self.get_last_not_null("ch1_freq", self.dut_test_data),
                "freq_tank_ch2": self.get_last_not_null("ch2_freq", self.dut_test_data),
                "ch1_min": self.get_last_not_null("ch1_min", self.dut_test_data),
                "ch1_max": self.get_last_not_null("ch1_max", self.dut_test_data),
                "ch2_min": self.get_last_not_null("ch2_min", self.dut_test_data),
                "ch2_max": self.get_last_not_null("ch2_max", self.dut_test_data)
            }
            if server_dict["device_id"] is None:
                unique_id_value = self.get_last_not_null("unique_id", self.dut_test_data)
                if unique_id_value is not None:
                   server_dict["device_id"] = unique_id_value
                else:
                   server_dict["device_id"] = 0

            if server_dict["transmit_current"] is None:
                server_dict["transmit_current"] = 0.0

            if server_dict["sleep_current"] is None:
                server_dict["sleep_current"] = 0.0

            if server_dict["device_type_hex"] is None:
                server_dict["device_type_hex"] = "0x00"
            
            if server_dict["use_case_hex"] is None:
                server_dict["use_case_hex"] = "0x00"

            if server_dict["advertising_whitelabel"] is None:
                server_dict["advertising_whitelabel"] = "0x00000000000000"

            if server_dict["pulse_counter"] is None:
                server_dict["pulse_counter"] = 0

            if server_dict["rssi"] is None:
                server_dict["rssi"] = 0

            # Try ping up to 3 times, sleeping 2 seconds between attempts
            for attempt in range(3):
                if ping():
                    break
                print(f"Ping attempt {attempt + 1} failed.")
                sleep(2)
            else:
                self.popup("", self.parent, "Sem conexão com a internet")
                self.stop_timer_requested.emit()
                return

            try:
                test_fail = False
                print("Test finished worker - server_dict:", json.dumps(remove_none(server_dict)))
                response = manufacture_device_register.post(remove_none(server_dict))
                if response is None:             
                    self.popup(None, self.parent, "Failed to upload test results to server.")
                    test_fail = True
                else:
                    if server_dict["test_successful"] is True:
                        self.dut_test_data["id"] = response

                        data = manufacture_device_register.get(device_id=server_dict["device_id"])
                        manufacture_register_manager.set(data=data["rows"][0])
                        print_counter = manufacture_register_manager.get_value("print_counter")
                            
                        self.line_edit_input_signal.emit(True)

                        if print_counter is None or print_counter < 1:
                            # TODO Testar essa condição
                            serial_printer_worker.print_label(str(self.dut_test_data["dut_id"]))
                        elif print_counter > 1:
                            self.timer_pause = True
                            def popup_with_response_handler(result):
                                print(f"Popup result: {result}")
                                if result is True:
                                    serial_printer_worker.print_label(str(self.dut_test_data["dut_id"]))
                                self.timer_pause = False
                            self.popup_with_response(None, self.parent, f"Etiqueta já foi impressa {print_counter} vezes.\r\nDeseja imprimir nova etiqueta?", on_response=popup_with_response_handler)

                        self.awaiting_input_event.wait()

                        if int(self.entered_device_id) == self.get_last_not_null("dut_id", self.dut_test_data):
                            self.debug_message(f"Valid Device ID entered: {self.entered_device_id}", None)
                            response = manufacture_device_register.publish(server_dict["external_reference"], server_dict["jiga_id_reference"])
                            if response is not None:
                                response = manufacture_device_register.inc_print_counter(server_dict["device_id"], self.dut_test_data["partial_test_time"])
                                if response is None:
                                    test_fail = True
                            else:
                                test_fail = True
                        else:
                            test_fail = True
                            self.debug_message(f"Invalid Device ID entered: {self.entered_device_id}", None)

                if test_fail is True:
                    self.dut_test_data["status"] = "fail"

                self.stop_timer_requested.emit()

            except Exception as e:
                self.popup(None, self.parent, "Failed to upload test results to server.")
                self.debug_message(f"Send to server error: {e}", None)
                self.dut_test_data["status"] = "fail"
                self.stop_timer_requested.emit()
           
        self.test_finished_thread = threading.Thread(target=worker, daemon=True, name="mechanical_water_test_finish_worker")
        self.test_finished_thread.start()

# Singleton instance
jig_mechanical_water_manager = JigMechanicalWaterManagerHandler()