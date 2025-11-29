import sys
import os
import json
import datetime
import time as custom_time
from app.qt_core import *
from app.messageHandler import *
from app.error_handler import *
from app.app_functions import *
from app.section_functions import *
import gl_server_http_api.login_functions as login_functions
from app.serialPrinterFunctions import *
from app.error_handler import *
from  gl_server_http_api.manufacture_device_register import *
from app.serialPrinterFunctions import *

class laserMarklManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(laserMarklManager, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self._initialized = True
        self.is_active = False
        self.laser_mark_handler_active = False

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.ui = parent.ui

            self.lineEditInput = self.ui.cardLaser.lineEdit
            self.labelMessage = self.ui.cardLaser.label
            self.btReset = self.ui.cardLaser.bt_2
            self.btRefresh = self.ui.cardLaser.bt_1

            self.btReset.clicked.connect(self.button_reset_handler)
            self.btRefresh.clicked.connect(self.button_refresh_handler)
            self.lineEditInput.returnPressed.connect(self.check_device_id)

            self.btReset.setVisible(False)

            self.serial_printer = serial_printer_worker
            self.serial_printer.data_received_emitter.connect(self.update_leaser_mark_label)
            
            self.awaiting_message = message_emitter.awaiting
            self.print_message = message_emitter.print
            self.unlock_message = app_functions_emitter.unlock
            self.page_handler = app_functions_emitter.page
            self.debug_message = app_functions_emitter.debug

        self.btRefresh.setVisible(True)
        self.awaiting_message(text=dict_message["awaiting_laser_command"], label=self.labelMessage, success=False)
        self.serial_printer.dict_laser = {}
        self.laser_mark_handler_active = False
        self.deviceId_in_test = ""

        self.ui.labelPageName.setText("Gravação a laser")
        self.ui.cardLaser.show()

    def check_device_id(self):
        if page_state_manager.get_active_page_name() == "laser_mark_page_label":
            response = self.laser_mark_handler()
            if response < 0:
                self.unlock_message(self.lineEditInput, self.btReset)
                self.btReset.setVisible(True)
                page_state_manager.set_page_error_flag(True)
                return -1
            else:
                self.lineEditInput.setEnabled(True)
                self.lineEditInput.clear()
                self.lineEditInput.setFocus()
                return 0

    def button_reset_handler(self):
        page_state_manager.set_page_error_flag(False)
        self.btReset.setVisible(False)
        self.error_message_active = False
        self.page_handler(self.lineEditInput, self.btReset, self.labelMessage)
        if self.laser_mark_handler_active:
            self.awaiting_message(text="Enter " + self.serial_printer.dict_laser.get("step"), label=self.labelMessage, success=True)
        else:
            self.awaiting_message(text=dict_message["awaiting_laser_command"], label=self.labelMessage, success=False)

    def button_refresh_handler(self):
        self.awaiting_message(text=dict_message["awaiting_laser_command"], label=self.labelMessage, success=False)
        self.laser_mark_handler_active = False
        self.serial_printer.dict_laser = {}
        self.deviceId_in_test = ""

    def update_leaser_mark_label(self, data):
        if page_state_manager.get_page_error_flag() is False:
            resp = self.laser_command_handler()
            if resp < 0:
                self.unlock_message(self.lineEditInput, self.btReset)
                self.btReset.setVisible(True)
            else:
                message = f"Enter {data}"
                self.awaiting_message(text=message, label=self.labelMessage, success=True)
                print(message)
        else:
            print("Error message not active")

    def laser_mark_handler(self):

        manufacture_register_manager.clear()
        section_model = login_manager.login_dict.get("model")
        section_partnumber = login_manager.login_dict.get("part_number")
        section_org_id = login_manager.login_dict.get("org_id")

        device_id_received = 0
        try:
            device_id_received = int(self.lineEditInput.text())
        except:
            self.print_message(str(device_id_received), dict_message["invalid_device_id"], self.labelMessage)
            self.debug_message(dict_message["invalid_device_id"], None)
            return error_handler.DEVICE_ID_NOT_NUMERIC

        if self.laser_mark_handler_active is False:
            self.print_message(str(device_id_received), dict_message["laser_command_not_received"], self.labelMessage)
            self.debug_message(dict_message["laser_command_not_received"], None)
            self.laser_mark_handler_active = False
            return error_handler.LASER_COMMAND_NOT_RECEIVED

        data = manufacture_device_register.get(device_id=device_id_received)

        if data["rows"] == []:
            self.print_message(str(device_id_received), dict_message["no_register_found"], self.labelMessage)
            self.debug_message(dict_message["no_register_found"], None)
            return error_handler.NO_REGISTER_FOUND

        manufacture_register_manager.set(data=data["rows"][0])
        model_device_id = manufacture_register_manager.get_value("model")
        draft_status = manufacture_register_manager.get_value("is_draft")
        
        if model_device_id != login_manager.login_dict.get("model"):
            self.print_message(str(device_id_received), dict_message["model_device_id_unmantch"], self.labelMessage)
            self.debug_message(dict_message["model_device_id_unmantch"], None)
            return error_handler.DEVICE_MODEL_NOT_MATCH

        draft_status = manufacture_register_manager.get_value("is_draft")
        if draft_status:
            self.print_message(str(device_id_received), dict_message["draft_is_true"], self.labelMessage, False)
            self.debug_message(dict_message["draft_is_true"], None)
            return error_handler.DEVICE_ID_DRAFT_TRUE

        flags = manufacture_device_register.readDeviceFlags(device_id=device_id_received, org_id=section_org_id).json().get("flags")

        if not flags:
            self.print_message(str(device_id_received), dict_message["no_flags_created"], self.labelMessage)
            self.debug_message(dict_message["no_flags_created"], None)
            return error_handler.FLAG_REGISTER_NOT_FOUND
        
        for flag in flags:
            if flag["flag"] == "dispatched":
                if flag["status"]:
                    self.print_message(str(device_id_received), dict_message["device_already_dispatched"], self.labelMessage)
                    self.debug_message(dict_message["device_already_dispatched"], None)
                    return error_handler.DEVICE_ALREADY_DISPATCHED

        step_laser = self.serial_printer.dict_laser.get("step")

        # TODO: Replace with manufacture-register value
        sta_mac = manufacture_device_register.get_value(device_id=device_id_received, value="mac_address_sta")
        eth_mac = manufacture_device_register.get_value(device_id=device_id_received, value="mac_address_eth")

        flag_map = {
            "device_id": ("device_id_laser", device_id_received),
            "sta_mac": ("sta_mac_laser", sta_mac), 
            "eth_mac": ("eth_mac_laser", eth_mac)  
        }

        if step_laser in flag_map:
            flag_name, laser_data = flag_map[step_laser]
            device_id_laser = next((f for f in flags if f["flag"] == flag_name), None)
            if device_id_laser and device_id_laser["status"]:
                self.print_message(str(device_id_received), dict_message["laser_true"], self.labelMessage)
                self.debug_message(dict_message["laser_true"], None)
                return error_handler.DEVICE_LASER_ALREADY_TRUE

        partnumber = login_manager.login_dict.get("partnumber")
        raw_data = login_manager.test_parameters_raw

        functional_test = None
        model = login_manager.login_dict.get("model_raw")
        partnumber = login_manager.login_dict.get("partnumber")
        # Loop through all versions for the model and check part_number
        for version in raw_data["data"]["models"].get(model, {}).get("version", []):
            if version.get('part_number') == partnumber:
                functional_test = version.get('functional_test')
                break
        
        if functional_test is not None:
            if not self.check_whitelabel_in_time_window(device_id_received, functional_test, 1000000):
                self.print_message(str(device_id_received), dict_message["functional_test_not_found"], self.labelMessage)
                self.debug_message(dict_message["functional_test_not_found"], None)
                return error_handler.FUNCTIONAL_TEST_NOT_FOUND
            
        print("Gravando laser")
        self.serial_printer.print_laser(str(laser_data) + "\r\n")
        manufacture_device_register.updateDeviceFlags(device_id=device_id_received, org_id=login_manager.login_dict.get("org_id"), device_id_laser=True)
        self.awaiting_message(text=dict_message["awaiting_laser_command"], label=self.labelMessage, success=False)
        await_laser = self.serial_printer.dict_laser.get("await") 
        
        if await_laser is False:
            self.serial_printer.dict_laser = {}

        self.laser_mark_handler_active = False
        return error_handler.SUCCESS

    def laser_command_handler(self):
        cmd_laser = self.serial_printer.dict_laser.get("cmd")
        step_laser = self.serial_printer.dict_laser.get("step")
        await_laser = self.serial_printer.dict_laser.get("await") 
        partnumber = login_manager.login_dict.get("partnumber")

        if cmd_laser != partnumber:
            self.print_message("", dict_message["laser_command_incompatible"], self.labelMessage)
            self.debug_message(dict_message["laser_command_incompatible"], None)
            self.laser_mark_handler_active = False
            return error_handler.LASER_COMMAND_INCOMPATIBLE

        self.laser_mark_handler_active = True
        return error_handler.SUCCESS

    def check_whitelabel_in_time_window(self, deviceId, functional_test, time_window_hours):
        section_token = login_manager.login_dict.get("token")

        resp = json.loads(manufacture_device_register.readSingleDeviceWhitelabel(device_id=deviceId))

        whitelabels = resp['whitelabels']

        now_ms = int(custom_time.time() * 1000)
        interval_milliseconds = 60 * 60 * 1000 * time_window_hours

        # Filter whitelabels within the time window
        filtered_whitelabels = [entry['whitelabel'] for entry in whitelabels if (now_ms - entry['tsmax']) <= interval_milliseconds]
        found_labels = [label for label in filtered_whitelabels if label in functional_test]

        if not found_labels:
            print("Not Found whitelabels in time window")
            return False

        print(f"Found whitelabels in time window: {found_labels}")
        return True
    
laser_mark = laserMarklManager()