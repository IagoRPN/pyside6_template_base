import sys
import os
import json
import gl_server_http_api.manufacture_device_register as manufacture
import gl_server_http_api.login_functions as login_functions
from app.section_functions import *
from app.qt_core import *
from app.messageHandler import *
from app.error_handler import *
from app.app_functions import *
from app.serialPrinterFunctions import *
from app.error_handler import *
from gl_server_http_api.device_register_functions import *
from app.outputfileHandler import *

class shipmentManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(shipmentManager, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self._initialized = True
        self.is_active = False

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.parent = parent
            self.ui = parent.ui

            self.lineEditInput = self.ui.cardShipment.lineEdit
            self.labelMessage = self.ui.cardShipment.label
            self.btReset = self.ui.cardShipment.bt_2
            self.btRefresh = self.ui.cardShipment.bt_1

            self.btReset.setVisible(False)

            self.btReset.clicked.connect(self.button_handler)
            self.lineEditInput.returnPressed.connect(self.check_device_id)
            
            self.awaiting_message = message_emitter.awaiting
            self.print_message = message_emitter.print
            self.unlock_message = app_functions_emitter.unlock
            self.page_handler = app_functions_emitter.page
            self.debug_message = app_functions_emitter.debug
            
            self.popup = popup_message_emitter.send

            create_file()

        self.btRefresh.setVisible(False)
        self.awaiting_message(text=dict_message["awaiting_device_id"], label=self.labelMessage, success=True)

        self.ui.labelPageName.setText("Expedição")
        self.ui.cardShipment.show()

    def check_device_id(self):
        if page_state_manager.get_active_page_name() == "shipment_page_label":
            response = self.shipment_handler()
            if response < 0:
                unlock_message_handler(self.lineEditInput, self.btReset)
                self.btReset.setVisible(True)
                page_state_manager.set_page_error_flag(True)
                return -1
            else:
                self.awaiting_message(text=dict_message["awaiting_device_id"], label=self.labelMessage, success=True)
                self.lineEditInput.setEnabled(True)
                self.lineEditInput.clear()
                self.lineEditInput.setFocus()
                return 0

    def button_handler(self):
        self.btReset.setVisible(False)
        page_handler(self.lineEditInput, self.btReset, self.labelMessage)
        self.awaiting_message(text=dict_message["awaiting_device_id"], label=self.labelMessage, success=True)
        page_state_manager.set_page_error_flag(False)

    def shipment_handler(self):
        device_id_received = 0
        try:
            device_id_received = int(self.lineEditInput.text())
        except:
            self.print_message(device_id=device_id_received, text=dict_message["invalid_device_id"], label=self.labelMessage)
            self.debug_message(dict_message["invalid_device_id"], None)
            return error_handler.DEVICE_ID_NOT_NUMERIC

        data = manufacture_device_register.get(device_id=device_id_received)

        if data["rows"] == []:
            self.print_message(device_id=device_id_received, text=dict_message["no_register_found"], label=self.labelMessage)
            self.debug_message(dict_message["no_register_found"], None)
            return error_handler.NO_REGISTER_FOUND
        
        model_device_id = manufacture_device_register.get_value(device_id=device_id_received, value="model")

        if model_device_id != login_manager.login_dict.get("model"):
            self.print_message(device_id=device_id_received, text=dict_message["model_device_id_unmantch"], label=self.labelMessage)
            self.debug_message(dict_message["model_device_id_unmantch"], None)
            return error_handler.DEVICE_MODEL_NOT_MATCH

        manufacture_register_manager.set(data=data["rows"][0])
        draft_status = manufacture_register_manager.get_value("is_draft")
        if draft_status:
            self.print_message(device_id=device_id_received, text=dict_message["draft_is_true"], label=self.labelMessage)
            self.debug_message(dict_message["draft_is_true"], None)
            return error_handler.DEVICE_ID_DRAFT_TRUE

        flags = manufacture_device_register.readDeviceFlags(device_id=device_id_received, org_id=login_manager.login_dict.get("org_id")).json().get("flags")
        if flags == []:
            self.print_message(device_id=device_id_received, text=dict_message["no_flags_created"], label=self.labelMessage)
            self.debug_message(dict_message["no_flags_created"], None)
            return error_handler.NO_FLAGS_CREATED
        false_flags = []
        for flag in flags:
            if flag["flag"] == "dispatched":
                if flag["status"]:
                    self.print_message(device_id=device_id_received, text=dict_message["device_already_dispatched"], label=self.labelMessage)
                    return error_handler.DEVICE_ALREADY_DISPATCHED
                else:
                    continue        
            if not flag["status"]:
                false_flags.append(flag["flag"])

        # TODO change message to what flags are false        
        if not false_flags == []:
            flags_str = ", ".join(false_flags)
            print(flags_str)
            self.debug_message(f"False: {flags_str}", None)
            self.print_message(device_id_received, f"{dict_message['device_flag_false']}\r\n{flags_str}", self.labelMessage)
            return error_handler.DEVICE_FLAGS_FALSE
                            
        #TODO package_is_ready: true
        resp = manufacture_device_register.setPackageIsReadyTrue(device=device_id_received)
        if resp.status_code == 201:
            self.debug_message("criado_device_register", None)

        elif resp.status_code == 400:
            if resp.json().get("message") == f"Não é possível continuar com o registro ou impressão da etiqueta, o dispositivo {device_id_received} já foi transferido para outra organização.":
                self.print_message(device_id=device_id_received, text=dict_message["device_org_not_match"], label=self.labelMessage)
                return error_handler.DEVICE_ORG_NOT_MATCH
        else:
            self.debug_message(f"{resp.json().get('message')}", None)

        org_id_device = device_register.get_value(device_id=device_id_received, value="org_id")
        partnumber = login_manager.login_dict.get("part_number")
        model = login_manager.login_dict.get("model")

        if login_manager.login_dict.get("org_id") == org_id_device:
            success_counter = get_last_count()
            self.debug_message(success_counter, None)
            success_counter = 0
            success_counter += 1
            #writes on output file
        if write_file(item=success_counter,device_id=device_id_received, model=model, partnumber=partnumber):
            self.lineEditInput.setEnabled(True)
            self.print_message(device_id=device_id_received, text=dict_message["device_ready_to_ship"], label=self.labelMessage, success=True)
            #TODO change the shipment flag to success
            manufacture_device_register.updateDeviceFlags(device_id=device_id_received, org_id=org_id_device, dispatched=True)
            manufacture_register_manager.clear()
            return error_handler.SUCCESS
        else:
            self.popup(None, self.parent, "Arquivo de saida aberto, Feche e tente novamente")
            return error_handler.FILE_WRITE_ERROR
    
shipment = shipmentManager()