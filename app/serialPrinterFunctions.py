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

class serialPrinterHandler(QObject):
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
        self.dict_laser = {"cmd": "", "step": "", "await_flag": ""}
        self.serial_handler = None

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
        self.btConnect.clicked.connect(self.connectPrinter)
        self.btRefresh.clicked.connect(self.serial_handler.refresh_comports)
        self.btTest.clicked.connect(self.test_printer)
        
        self.debug_message = app_functions_emitter.debug

    def printer_serial_data_handler(self, data):
        try:
            self.dict_laser = json.loads(data.rstrip("+"))
            if isinstance(self.dict_laser, dict):
                message = (f"Command: {self.dict_laser.get('cmd')} | Step: {self.dict_laser.get('step')} | Await: {self.dict_laser.get('await')}")
                print(message)
                self.debug_message(message, None)
                self.data_received_emitter.emit(str(self.dict_laser.get('step', '')))
            else:
                print(f"Received: {self.dict_laser}")
        except Exception as e:
            print("Data handler error:", e)


    def connectPrinter(self):
        if self.serial_handler.connect_serial(baudrate=9600):
            self.comboBox.setDisabled(True)
            updateButtonStyle(self.btConnect, "CONNECTED", True)
            # self.ui.printerStatus.setEnabled(True)
        else:
            self.comboBox.setDisabled(False)
            updateButtonStyle(self.btConnect, "DISCONNECTED", False)
            # self.ui.printerStatus.setEnabled(False)
            
    def clear_laser_mark_status(self):
        self.dict_laser = {"cmd": "", "step": "", "await_flag": ""}

    def test_printer(self):
        self.print_label("TESTE")

    def print_label(self, device_id):
        path = local_path()
        try:
            with open(os.path.join(path, "etiqueta", "etiqueta.dat"), "r") as f:
                data = f.read()
            if data:
                data = data.replace("MODEL", login_manager.login_dict.get("model"))
                data = data.replace("DEVICE_ID", device_id)
                print("Data to send to printer:", data)
                self.serial_handler.write_data(data)
        except Exception as e:
            print(f"Label print error: {e}")

    def print_laser(self, data):
        print("Data to send to laser:", data)
        self.serial_handler.write_data(data)

    def serial_printer_status(self):
        return self.serial_handler.serial_is_open()
   
serial_printer_worker = serialPrinterHandler()
