import re
import os
import json
import threading
from queue import Queue, Empty
from gl_serial_api.serial_functions import *
from app.app_functions import *
from app.section_functions import *
from app.qt_core import *
from datetime import datetime, timedelta
from time import sleep
from app.serialFunctions import SerialHandler

class serialScanHandler(QObject):
    _instance = None
    data_received_emitter = Signal(str)


    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if getattr(self, '_initialized', False):
            return
        super().__init__()
        self._initialized = True
        self.serialPrinter = None
        self.serial_handler = None
        self.dict_scan = {"device_id": "", "device_type": "", "use_case": "", "local_timestamp": "", "device_timestamp": "", "whitelabel": "", "mac_address": "", "rssi": "", "adv_type": "", "adv_type_str": ""}

        #{"device_id":"1847005564","device_type":"17","use_case":"03","local_timestamp":1978,"device_timestamp":4104094,"whitelabel":"00:00:e2:3b:2f:00:00","mac_address":"60:BB:FB:58:5C:0E (random)","rssi":-67,"adv_type":3,"adv_type_str":"non-connectable"}"

    def setup(self, parent):
        self.ui = parent.ui

        self.comboBox = self.ui.serialPrinterCard.comboBoxSerial
        self.btConnect = self.ui.serialPrinterCard.btSerialConnect
        self.btRefresh = self.ui.serialPrinterCard.btSerialRefresh
        self.btTest = self.ui.serialPrinterCard.btSerialTest
        self.labelConnection = self.ui.serialPrinterCard.labelSerialConnect

        self.labelConnection.setText("GL SCAN")
        self.serial_handler = SerialHandler(serialController=self.serialPrinter, comboBox=self.comboBox, data_handler=self.printer_serial_data_handler)
        self.serial_handler.start()
        self.serial_handler.refresh_comports()
        self.btConnect.clicked.connect(self.connectScan)
        self.btRefresh.clicked.connect(self.serial_handler.refresh_comports)
        # self.btTest.clicked.connect(self.test_printer)
        
        self.debug_message = app_functions_emitter.debug

    def printer_serial_data_handler(self, data):
        try:
            self.debug_message(data, None)
            self.data_received_emitter.emit(data)
            print(f"Received: {data}")
        except Exception as e:
            print("Data handler error:", e)


    def connectScan(self):
        if self.serial_handler.connect_serial(baudrate=115200):
            self.comboBox.setDisabled(True)
            updateButtonStyle(self.btConnect, "CONNECTED", True)
            self.ui.glTelcoCard.show()
            # self.ui.printerStatus.setEnabled(True)
        else:
            self.comboBox.setDisabled(False)
            updateButtonStyle(self.btConnect, "DISCONNECTED", False)
            self.ui.glTelcoCard.hide()
            # self.ui.printerStatus.setEnabled(False)
            

    def serial_printer_status(self):
        return self.serial_handler.serial_is_open()
    
    def send_device_id_filter(self, device):
        if self.serial_handler.serial_is_open():
            command = {"device_id":f"{device}\n"}
            self.serial_handler.write_data(command)
            self.debug_message(f"Sent command: {command.strip()}", None)
        else:
            self.debug_message("Serial port is not open. Cannot send command.", None)
    
    
   
serial_scan_worker = serialScanHandler()
