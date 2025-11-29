import sys
import os
import json
from app.qt_core import *
from app.messageHandler import *
from app.error_handler import *
from app.outputfileHandler import *
from app.app_functions import *
from app.section_functions import *
import app.section_functions as sections
import gl_server_http_api.manufacture_device_register as manufacture
import gl_server_http_api.device_register_functions as device
import gl_server_http_api.login_functions as login_functions

class resetFlagsManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(resetFlagsManager, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self._initialized = True
        self.is_active = False
        self.device_id = ""

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
           
            self.parent = parent
            self.ui = parent.ui

            self.lineEditInput = self.ui.cardResetFlags.lineEditDeviceIdFlags
            self.labelDeviceId = self.ui.cardResetFlags.labelDeviceIdFlags
            self.labelResetFlag = self.ui.cardResetFlags.labelResetFlag
            self.tableFlags = self.ui.cardResetFlags.tableFlags
            self.comboBoxFlags = self.ui.cardResetFlags.comboBoxFlags
            self.btResetFlag = self.ui.cardResetFlags.btResetFlag
            self.lineEditOrgID = self.ui.cardResetFlags.lineEditOrgID

            self.btResetFlag.clicked.connect(self.button_handler)
            self.lineEditInput.returnPressed.connect(self.check_device_id)
            
            self.awaiting_message = message_emitter.awaiting
            self.print_message = message_emitter.print
            self.unlock_message = unlock_message_handler
            self.debug_message = app_functions_emitter.debug
            self.popup = popup_message_emitter.send

        self.ui.labelPageName.setText("Gerenciamento do flags")
        self.ui.cardResetFlags.show()

    def check_device_id(self):
        if page_state_manager.get_active_page_name() == "reset_flags_page_label":
            self.lineEditInput.setEnabled(False)
            response = self.reset_flag_handler()

            self.lineEditInput.setEnabled(True)
            self.lineEditInput.clear()
            self.lineEditInput.setFocus()

    def button_handler(self):
        self.debug_message("Button Pressed", None)
        self.reset_flag()

    def reset_flag_handler(self):
        self.tableFlags.setRowCount(0)
        self.comboBoxFlags.clear()
        self.labelDeviceId.clear()

        section_token = login_manager.login_dict.get("token")
        section_org_id = login_manager.login_dict.get("org_id")
        device_id = 0

        try:
            device_id_input = self.lineEditInput.text()
            if device_id_input == "":
                print(f"Checking Device ID... {device_id_input} is empty")
                self.labelDeviceId.setText("N/A")
                return
            device_id = int(device_id_input)
        
        except:
            device_id = 0
            self.popup(device_id=str(device_id), text=dict_message["invalid_device_id"], parent=self.parent)
            self.debug_message(dict_message["invalid_device_id"], None)
            return error_handler.DEVICE_ID_NOT_NUMERIC
        
        print(f"Checking Device ID... {device_id}")
        org_id = self.lineEditOrgID.text()
        if org_id == "":
            self.popup(device_id=str(""), text=dict_message["invalid_org_id"], parent=self.parent)
            return

        resp_data = manufacture_device_register.readDeviceFlags(device_id=device_id, org_id=org_id)
        self.device_id = str(device_id)

        data = manufacture_device_register.get(device_id=self.device_id)

        if data["rows"] == []:
            self.popup(device_id=self.device_id, text=dict_message["no_register_found"], parent=self.parent)
            self.debug_message(dict_message["no_register_found"], None)
            return error_handler.NO_REGISTER_FOUND
        
        flags = resp_data.json().get("flags")
        self.labelDeviceId.setText(self.device_id)

        self.buildTable(flags=flags)

        return error_handler.SUCCESS

    def reset_flag(self):
        section_org_id = login_manager.login_dict.get("org_id")

        flags_dict = {
            f"{self.comboBoxFlags.currentText()}":False
        }
        resp = manufacture_device_register.updateDeviceFlags(self.device_id,
                                section_org_id,
                                **flags_dict)
        resp_data = manufacture_device_register.readDeviceFlags(device_id=self.device_id, org_id=section_org_id)
        flags = resp_data.json().get("flags")

        self.buildTable(flags=flags)
        self.debug_message(resp, None)


    def buildTable(self, flags: dict):
        self.tableFlags.setRowCount(0)
        self.comboBoxFlags.clear()

        try:
            resp = manufacture_device_register.get(device_id=self.device_id)

            manufacture_data = resp.get("rows")[0]

            for key in manufacture_data:
                column = self.tableFlags.columnCount()
                self.tableFlags.insertColumn(column)
        except Exception as e:
            self.debug_message(e, None)

        
        for flag in flags:
            flag_name = flag["flag"]
            status = flag["status"]
            created_at = flag["created_at"]
            updated_at = flag["updated_at"]
            created_by = flag["created_by"]
            updated_by = flag["updated_by"]

            flag_item = QTableWidgetItem(flag_name)
            status_item = QTableWidgetItem(str(status))
            created_at_item = QTableWidgetItem(created_at)
            updated_at_item = QTableWidgetItem(updated_at)
            created_by_item = QTableWidgetItem(str(created_by))
            updated_by_item = QTableWidgetItem(str(updated_by))

            row = self.tableFlags.rowCount()
            self.tableFlags.insertRow(row)
            self.tableFlags.setItem(row, 0, flag_item)
            self.tableFlags.setItem(row, 1, status_item)
            self.tableFlags.setItem(row, 2, created_at_item)
            self.tableFlags.setItem(row, 3, updated_at_item)
            self.tableFlags.setItem(row, 4, created_by_item)
            self.tableFlags.setItem(row, 5, updated_by_item)

            self.debug_message(f"row inserted: flag {flag['flag']} status {flag['status']} created_at {flag['created_at']} updated_at {flag['updated_at']} created by {flag['created_by']} updated_at {flag['updated_by']}", None)

            if status:
                self.comboBoxFlags.addItem(flag_name)

            start_column = 6
            for key in manufacture_data:
                item = manufacture_data[key]
                table_item = QTableWidgetItem(str(item))
                self.tableFlags.setItem(row, start_column, table_item)
                start_column += 1

        '''
        for data in manufacture_data:
            
            jiga_id_reference = data["jiga_id_reference"]
            test_result = data["test_result"]
            test_successful = data["test_successful"]
            print_counter = data["print_counter"]
            external_reference = data["external_reference"]
            is_draft = data["is_draft"]
            test_time = data["test_time"]
            package_is_ready = data["package_is_ready"]
            device_type_hex = data["device_type_hex"]
            use_case_hex = data["use_case_hex"]
            rssi = data["rssi"]
            transmit_current = data["transmit_current"]
            sleep_current = data["sleep_current"]
            firmware_version = data["firmware_version"]
            model = data["model"]
            tested_at = data["tested_at"]
            laser_mark_flag = data["laser_mark_flag"]
            freq_tank_ch1 = data["freq_tank_ch1"]
            freq_tank_ch2 = data["freq_tank_ch2"]
            test_firmware_version = data["test_firmware_version"]
            ch1_min = data["ch1_min"]
            ch1_max = data["ch1_max"]
            ch2_min = data["ch2_min"]
            ch2_max = data["ch2_max"]
            pulse_counter = data["pulse_counter"]
            ble_firmware_version = data["ble_firmware_version"]
            advertising_whitelabel = data["advertising_whitelabel"]
            mac_address_sta = data["mac_address_sta"]
            mac_address_eth = data["mac_address_eth"]
            segger_reference = data["segger_reference"]
            config_id = data["config_id"]
            '''
reset_flags = resetFlagsManager()
