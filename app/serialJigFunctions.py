import re
import os
import time  # Explicit import for time.sleep
import json
import threading
from queue import Queue, Empty
from gl_serial_api.serial_functions import *
from app.section_functions import *
from app.qt_core import *
from time import sleep
from app.serialFunctions import SerialHandler
#from jig.mechanical_water_functions import *
#from jig.mechanical_water_repair_functions import *
#from jig.utilities_water_functions import *
#from jig.cmd_functions import *

class serialJigHandler():
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if getattr(self, '_initialized', False):
            return
        self._initialized = True
        self.serialJig = None
        self.jig_dict = {"model": "", "version": "", "category": "", "jiga_id_reference": ""}
        self.serial_handler = None
        self.is_active = False
        self.response_timer = None  # Timer for disconnect

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.parent = parent
            self.ui = parent.ui
            
            # parent.serialJigCard.frame.setMinimumWidth(350)
            # parent.serialJigCard.frame.setMaximumWidth(350)

            # self.comboBox = self.ui.serialJigCard.comboBoxSerial
            # self.btConnect = self.ui.serialJigCard.btSerialConnect
            # self.btRefresh = self.ui.serialJigCard.btSerialRefresh
            # self.btTest = self.ui.serialJigCard.btSerialTest
            # self.labelConnection = self.ui.serialJigCard.labelSerialConnect

            # self.btTest.setVisible(bool(False))
            # self.labelConnection.setText("Jig")

            # self.serial_handler = SerialHandler(serialController=self.serialJig, comboBox=self.comboBox, data_handler=self.jig_serial_data_handler)
            # self.serial_handler.start()
            # self.serial_handler.refresh_comports()
            # self.btConnect.clicked.connect(self.connectJig)
            # self.btRefresh.clicked.connect(self.serial_handler.refresh_comports)
            
            self.debug_message = app_functions_emitter.debug
            self.popup = popup_message_emitter.send

    def jig_serial_data_handler(self, data):
        # Cancel the response timer if data is received
        if self.response_timer is not None:
            self.response_timer.cancel()
            self.response_timer = None

        try:
            self.jig_dict = json.loads(data)
            if isinstance(self.jig_dict, dict):
                print("Jig data received for debug handler:", data)

                jig_model = self.jig_dict.get("model", "").upper().removeprefix("GL")
                jig_model = f"GL-{jig_model}"
                section_model = login_manager.login_dict.get("model")

                if jig_model in section_model:
                    print(f"Selected page: {page_state_manager.get_active_page_name()}")
                    if "GL-M" in section_model:
                        if page_state_manager.get_active_page_name() == "mechanical_water_jig_page_label":
                            jig_mechanical_water_manager.jig_debug_handler(str(self.jig_dict))
                        elif page_state_manager.get_active_page_name() == "mechanical_water_repair_page_label":
                            jig_mechanical_water_repair_manager.jig_debug_handler(str(self.jig_dict))
                    elif "GL-W" in section_model:
                        if page_state_manager.get_active_page_name() == "utilities_water_jig_page_label":
                            jig_utilities_water_manager.jig_debug_handler(str(self.jig_dict))
                        elif page_state_manager.get_active_page_name() == "utilities_water_repair_page_label":
                            jig_utilities_water_manager.jig_debug_handler(str(self.jig_dict))

                    if "jiga_id_reference" in self.jig_dict:
                        self.cmd = cmdFunctionsBLE(self.ui, "")
                        result_dict = self.cmd.get_device_info()

                        test_parameter_manager.jig_dict["jig_id_reference"] = self.jig_dict.get("jiga_id_reference", None)
                        test_parameter_manager.jig_dict["jig_version"] = self.jig_dict.get("version", None)
                        test_parameter_manager.jig_dict["commander_version"] = result_dict.get("commander_version", None)
                        test_parameter_manager.jig_dict["jlink_version"] = result_dict.get("jlink_version", None)
                        test_parameter_manager.jig_dict["serial_numbers"] = result_dict.get("serial_numbers", None)
                        self.debug_message(f"Jiga ID: {test_parameter_manager.jig_dict['jig_id_reference']} | Jig Version: {test_parameter_manager.jig_dict['jig_version']} | Commander: {test_parameter_manager.jig_dict['commander_version']} | Jlink: {test_parameter_manager.jig_dict['jlink_version']} | Serial Numbers: {test_parameter_manager.jig_dict['serial_numbers']}", None)
                else:
                    self.connectJig()
                    self.popup(None, self.parent, f"O modelo de Jig '{jig_model}' conectado não corresponde ao modelo selecionado '{section_model}'. Por favor, conecte o jig correto.")
            else:
                print(f"Received: {self.jig_dict}")
        except Exception as e:
            print("Data handler error:", e)
            self.debug_message(f"serialJigHandler error: {e}", None)
 
    def connectJig(self):
        if self.serial_handler.connect_serial(baudrate=115200):
            self.send_jig("{\"cmd\":\"jiga_id\"}\r\n")
            self.comboBox.setDisabled(bool(True))
            updateButtonStyle(self.btConnect, "CONNECTED", True)
            self.ui.jigStatus.setEnabled(bool(True))

            # Start/Restart the response timer
            if self.response_timer is not None:
                self.response_timer.cancel()
            self.response_timer = threading.Timer(2.0, self.disconnect_jig_due_to_timeout)
            self.response_timer.start()
        else:
            self.comboBox.setDisabled(bool(False))
            updateButtonStyle(self.btConnect, "DISCONNECTED", False)
            self.ui.jigStatus.setEnabled(bool(False))

    def category_validation(self):
        pass

    def send_jig(self, data):
        print("Data to send to jig:", data)
        self.serial_handler.write_data(data)

    def disconnect_jig_due_to_timeout(self):
        self.popup(None, self.parent, "No response from jig.\r\nDisconnecting...")
        self.connectJig()

    def serial_jig_status(self):
        return self.serial_handler.serial_is_open()
    
serial_jig_worker = serialJigHandler()

