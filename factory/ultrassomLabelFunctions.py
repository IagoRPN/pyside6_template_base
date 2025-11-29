import sys
import os
import json
import threading
from gl_server_http_api.manufacture_device_register import *
import gl_server_http_api.login_functions as login_functions
from app.section_functions import *
from app.qt_core import *
from app.messageHandler import *
from app.error_handler import *
from app.app_functions import *
from app.serialPrinterFunctions import *
from app.error_handler import *

class UltrassomLabelManager(QObject):
    _instance = None
    response_handler_signal = Signal(int)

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

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.ui = parent.ui

            self.lineEditInput = self.ui.cardUltrassom.lineEdit
            self.labelMessage = self.ui.cardUltrassom.label
            self.btReset = self.ui.cardUltrassom.bt_2
            self.btRefresh = self.ui.cardUltrassom.bt_1

            self.btReset.clicked.connect(self.button_handler)
            self.lineEditInput.returnPressed.connect(self.check_device_id)
            self.btReset.setVisible(False)

            self.serial_printer = serial_printer_worker
            self.response_handler_signal.connect(self.response_handler)            
            
            self.awaiting_message = message_emitter.awaiting
            self.print_message = message_emitter.print
            self.unlock_message = app_functions_emitter.unlock
            self.debug_message = app_functions_emitter.debug

        self.btRefresh.setVisible(False)
        self.awaiting_message(dict_message["awaiting_device_id"], self.labelMessage, True)
        
        self.ui.labelPageName.setText("Impressão de etiqueta")
        self.ui.cardUltrassom.show()

    def check_device_id(self):
        self.lineEditInput.setEnabled(False)
        def worker():
            result = self.ultrassom_label_handler()
            self.response_handler_signal.emit(result)
        threading.Thread(target=worker, daemon=True, name=f"{login_manager.login_dict.get('model_raw')}_ultrassom_label_worker").start()

    def response_handler(self, response):
        if response < 0:
            self.unlock_message(self.lineEditInput, self.btReset)
            self.btReset.setVisible(True)
            page_state_manager.set_page_error_flag(True)
            return -1
        else:
            self.awaiting_message(dict_message["awaiting_device_id"], self.labelMessage, True)
            self.lineEditInput.setEnabled(True)
            self.lineEditInput.clear()
            self.lineEditInput.setFocus()
            return 0

    def button_handler(self):
        self.btReset.setVisible(False)
        page_handler(self.lineEditInput, self.btReset, self.labelMessage)
        self.awaiting_message(dict_message["awaiting_device_id"], self.labelMessage, True)
        page_state_manager.set_page_error_flag(False)

    def ultrassom_label_handler(self):
        manufacture_register_manager.clear()
        section_model = login_manager.login_dict.get("model")
        section_partnumber = login_manager.login_dict.get("part_number")
        device_id = 0

        section_org_id = login_manager.login_dict.get("org_id")
        if not isinstance(section_org_id, int):
            self.print_message("", dict_message["invalid_org_id"], self.labelMessage, False)
            self.debug_message(dict_message["invalid_org_id"], None)
            return error_handler.DEVICE_ORG_NOT_MATCH
       
        try:
            device_id = int(self.lineEditInput.text())
        except:
            self.print_message(str(device_id), dict_message["invalid_device_id"], self.labelMessage, False)
            self.debug_message(dict_message["invalid_device_id"], None)
            return error_handler.DEVICE_ID_NOT_NUMERIC

        data = manufacture_device_register.get(device_id=str(device_id))

        if data["rows"] == []:
            self.print_message(str(device_id), dict_message["no_register_found"], self.labelMessage, False)
            self.debug_message(dict_message["no_register_found"], None)
            return error_handler.NO_REGISTER_FOUND

        manufacture_register_manager.set(data=data["rows"][0])
        model = manufacture_register_manager.get_value("model")
        model_match = model == section_model

        self.debug_message(f"Model: {model} <-> {section_model}", None)

        if not model_match:
            self.print_message(str(device_id), dict_message["model_device_id_unmantch"], self.labelMessage, False)
            self.debug_message(dict_message["model_device_id_unmantch"], None)
            return error_handler.DEVICE_MODEL_NOT_MATCH

        flags = manufacture_device_register.readDeviceFlags(device_id, section_org_id).json().get("flags")
        for flag in flags:
            if flag["flag"] == "dispatched":
                if flag["status"]:
                    self.print_message(str(device_id), dict_message["device_already_dispatched"], self.labelMessage, False)
                    return error_handler.DEVICE_ALREADY_DISPATCHED

        draft_status = manufacture_register_manager.get_value("is_draft")
        if draft_status:
            self.print_message(str(device_id), dict_message["draft_is_true"], self.labelMessage, False)
            self.debug_message(dict_message["draft_is_true"], None)
            return error_handler.DEVICE_ID_DRAFT_TRUE

        flags = manufacture_device_register.readDeviceFlags(device_id, section_org_id).json().get("flags")

        if not flags:
            available_flags = test_parameter_manager.get_flags()
            manufacture_device_register.createDeviceFlagsAsFalse(device_id, section_org_id, available_flags)
            flags = manufacture_device_register.readDeviceFlags(device_id, section_org_id).json().get("flags")
            print(flags)

        ultrassom_flag = next((f for f in flags if f["flag"] == "ultrassom_label"), None)
        if ultrassom_flag and ultrassom_flag["status"]:
            self.print_message(str(device_id), dict_message["ultrassom_label_true"], self.labelMessage, False)
            self.debug_message(dict_message["ultrassom_label_true"], None)
            return error_handler.ULTRASSOM_LABEL_ALREADY_TRUE

        message = str(device_id) + '\n' + dict_message["ultrassom_success"]
        self.serial_printer.print_label(str(device_id))
        self.print_message(str(device_id), message, self.labelMessage, True)
        manufacture_device_register.updateDeviceFlags(device_id=device_id, org_id=section_org_id, ultrassom_label=True)
        sleep(1)
        return error_handler.SUCCESS
        
ultrassom_label = UltrassomLabelManager()
