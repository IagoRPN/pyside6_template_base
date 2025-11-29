import json
import threading
import time
import os
from turtle import tilt
from app.section_functions import *
from app.serialJigFunctions import *
from time import sleep
from jig.cmd_functions import *
from app.qt_core import *
from GL_Factory_Interface_Design.widgets.ui_jig_info_card import Ui_jigInfoCard
from GL_Factory_Interface_Design.widgets.ui_test_result_card import Ui_testResultCard
from GL_Factory_Interface_Design.widgets.ui_jig_test_card import Ui_jigTestCard

from jig.jig_functions import *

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

class JigUtilitiesWaterManagerHandler(QObject):
    _instance = None
    update_card_emitter = Signal(object, str, str)  # card, label, status

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        if getattr(self, "_initialized", False):
            return
        self._initialized = True
        self.is_active = False
        self.is_running = False
        self.jiga_id_reference = None

        self.section_test_data = {
            "bootloader": "",
            "firmware_test": "",
            "firmware_release": "",
            "commander_version": "",
            "jlink_version": "",
            "segger_reference": "",
            "jig_id_reference": "",
            "model": "",
        }

        self.parameters = {
            "mag_switch": None,
            "input_min": None,
            "input_max": None,
            "rssi_max": None,
            "rssi_min": None,
            "transmitting_current_min": None,
            "transmitting_current_max": None,
            "sleep_current_min": None,
            "sleep_current_max": None,
            "feed3v_min": None,
            "feed3v_max": None,
            "tilt_min": None,
            "tilt_max": None
        }

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.parent = parent
            self.ui = parent.ui

            self.cmd = cmdFunctionsBLE(self.ui, "EFR32BG21A020F512IM32")

            # Ensure page_2 has a layout
            if not self.ui.page_3.layout():
                self.ui.page_layout = QVBoxLayout(self.ui.page_3)
                self.ui.page_layout.setContentsMargins(5,5,5,5)
                self.ui.page_layout.setSpacing(0)
                self.ui.page_3.setLayout(self.ui.page_layout)

            self.ui.test_frame = QFrame()
            self.ui.test_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            self.ui.test_frame_layout = QVBoxLayout(self.ui.test_frame)
            self.ui.test_frame_layout.setContentsMargins(0,0,0,0)
            self.ui.test_frame_layout.setSpacing(0)

            self.ui.cardJigTest = JigTestCardComponent()
            self.ui.test_frame_layout.addWidget(self.ui.cardJigTest)

            # Create a scroll area and add test_frame to it
            self.ui.test_scroll_area = QScrollArea(self.ui.page_3)
            self.ui.test_scroll_area.setWidgetResizable(True)
            self.ui.test_scroll_area.setWidget(self.ui.test_frame)
            self.ui.test_scroll_area.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

            # Add the scroll area to page_2's layout
            self.ui.page_3.layout().addWidget(self.ui.test_scroll_area)

            self.ui.cardJigTest.findChild(QFrame, "frame_01").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_02").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_03").hide()

           # Card definitions: (attribute, layout, component, frame, margins)
            card_defs = [
                ("card_jig_info", "frame_card_jig_info_layout", JigInfoCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_00"), (0,0,0,0)),
                ("card_program_test", "frame_card_program_test_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_10"), (0,0,0,0)),
                ("card_program_release", "frame_card_program_release_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_11"), (0,0,0,0)),
                ("card_dut_id", "frame_card_dut_id_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_20"), (0,0,0,0)),
                ("card_mag_switch", "frame_card_mag_switch_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_21"), (0,0,0,0)),
                ("card_tilt_sensor", "frame_card_tilt_sensor_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_22"), (0,0,0,0)),
                ("card_input1", "frame_card_input1_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_30"), (0,0,0,0)),
                ("card_input2", "frame_card_input2_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_31"), (0,0,0,0)),
                ("card_noload3v", "frame_card_noload3v_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_32"), (0,0,0,0)),
                ("card_load3v", "frame_card_load3v_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_40"), (0,0,0,0)),
                ("card_rssi", "frame_card_rssi_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_41"), (0,0,0,0)),
                ("card_whitelabel", "frame_card_whitelabel_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_42"), (0,0,0,0)),
                ("card_transmitting_current", "frame_card_transmitting_current_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_50"), (0,0,0,0)),
                ("card_sleep_current", "frame_card_sleep_current_layout", TestResultCardComponent, self.ui.cardJigTest.findChild(QFrame, "frame_51"), (0,0,0,0)),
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

            self.ui.cardJigTest.findChild(QFrame, "frame_12").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_13").hide()

            self.ui.cardJigTest.findChild(QFrame, "frame_23").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_33").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_43").hide()

            self.ui.cardJigTest.findChild(QFrame, "frame_52").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_53").hide()

            self.ui.cardJigTest.findChild(QFrame, "frame_61").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_62").hide()
            self.ui.cardJigTest.findChild(QFrame, "frame_63").hide()

            self.labelTestTime = self.card_graphic.label_result
            self.jiga_id_label = self.card_jig_info.labelInfoJiga

            self.btStart = self.card_jig_info.btStartJig
            self.btStart.clicked.connect(self.jig_debug)

            self.comboBox = self.card_jig_info.comboBoxSegger
            self.comboBox.currentIndexChanged.connect(self.segger_reference_changed)

            self.debug_message = app_functions_emitter.debug
            self.update_card = jig_functions.update_card

        self.update_card(self.card_graphic, "RESULT", "PASS")
        self.ui.labelPageName.setText("Jig de Teste")

        try: 
            parameters = test_parameter_manager.get_parameters()
            self.parameters = {
                "mag_switch": parameters.get("mag_switch"),
                "input_min": parameters.get("input_min"),
                "input_max": parameters.get("input_max"),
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

    def config_handler(self, data):
        if self.ui is None:
            print("UI not set for JigManager.")
            return       

        try:
            if isinstance(data, str) and data.strip().startswith("{") and "'" in data:
                data = data.replace("'", '\"')
            json_data = json.loads(data)            

            if "jiga_id_reference" in json_data:
                jiga_id = json_data.get("jiga_id_reference", None)

                result_dict = self.cmd.get_device_info()
                self.debug_message(f"Commander: {result_dict['commander_version']} | Jlink: {result_dict['jlink_version']} | Serial Numbers: {result_dict['serial_numbers']}", None)
                print(f"Received jiga_id_reference: {jiga_id}")
                self.jiga_id_reference = jiga_id
                self.jiga_id_label.setText(f"Jig ID: {jiga_id} | Config ID: {test_parameter_manager.get_config_id()}")

        except Exception as e:
            print(f"JSON decode error: {e}")          
            print(traceback.format_exc())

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

            if "jiga_id_reference" in json_data:
                jiga_id = json_data.get("jiga_id_reference", None)

                result_dict = self.cmd.get_device_info()
                self.debug_message(f"Commander: {result_dict['commander_version']} | Jlink: {result_dict['jlink_version']} | Serial Numbers: {result_dict['serial_numbers']}", None)
                print(f"Received jiga_id_reference: {jiga_id}")
                self.jiga_id_reference = jiga_id
                self.jiga_id_label.setText(f"Jig ID: {jiga_id} | Config ID: {test_parameter_manager.get_config_id()}")

            if "test_step" in json_data:
                print(json_data)
                # self.run_test_handler.emit(data)

        except Exception as e:
            print(f"JSON decode error: {e}")          

    def jig_debug(self):
        self.send_data("{\"step\":\"status_flash\"}\r\n")
        # self.send_data("{\"step\":\"start_test\"}\r\n")

    def reset_jig_ui(self):
        try:
            card_label_pairs = [
                (self.card_program_test, f"{self.section_test_data['bootloader']}\r\n{self.section_test_data['firmware_test']}"),
                (self.card_dut_id, "DUT ID"),
                (self.card_mag_switch, f"MAG SWITCH\r\n({self.parameters.get('mag_switch')})"),
                (self.card_tilt_sensor, f"TILT SENSOR\r\n({self.parameters.get('tilt_min')} ~ {self.parameters.get('tilt_max')})"),
                (self.card_input1, f"INPUT 1\r\n({self.parameters.get('input_min')} ~ {self.parameters.get('input_max')})"),
                (self.card_input2, f"INPUT 2\r\n({self.parameters.get('input_min')} ~ {self.parameters.get('input_max')})"),
                (self.card_noload3v, f"NOLOAD 3V\r\n({self.parameters.get('feed3v_min')} ~ {self.parameters.get('feed3v_max')} V)"),
                (self.card_load3v, f"LOAD 3V\r\n({self.parameters.get('feed3v_min')} ~ {self.parameters.get('feed3v_max')} V)"),
                (self.card_transmitting_current, f"TRANSMITTING CURRENT\r\n({self.parameters.get('transmitting_current_min') * 1000000} ~ {self.parameters.get('transmitting_current_max') * 1000000} uA)"),
                (self.card_sleep_current, f"SLEEP CURRENT\r\n({self.parameters.get('sleep_current_min') * 1000000} ~ {self.parameters.get('sleep_current_max') * 1000000} uA)"),
                (self.card_rssi, f"RSSI\r\n({self.parameters.get('rssi_min')} ~ {self.parameters.get('rssi_max')})"),
                (self.card_whitelabel, "WHITELABEL"),
                (self.card_program_release, f"{self.section_test_data['bootloader']}\r\n{self.section_test_data['firmware_release']}"),
            ]
            for card, label in card_label_pairs:
                card.frame_input.setVisible(bool(False))
                card.frame_status.setVisible(bool(False))
                card.framePulsesGraphic.setVisible(bool(False))
                self.update_card(card, label, "AWAITING")

            self.card_graphic.frame_input.setVisible(bool(False))
            self.card_graphic.frame_status.setVisible(bool(False))
            self.card_graphic.framePulsesGraphic.setVisible(bool(False))
        except Exception as e:
            print(f"Error resetting jig UI: {e}")
            self.debug_message(f"reset_jig_ui: {e}", None)

jig_utilities_water_manager = JigUtilitiesWaterManagerHandler()