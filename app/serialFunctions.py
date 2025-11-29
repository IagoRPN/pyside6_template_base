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

class SerialHandler(threading.Thread):
    def __init__(self, serialController=None, comboBox=None, data_handler=None):
        super().__init__()
        self.data_queue = Queue()
        self.serial = serialController
        self.comboBox = comboBox
        self.running = False
        self.data_handler = data_handler if data_handler else self.serial_data_handler

    def run(self):
        self.running = True
        while self.running:
            try:
                data = self.data_queue.get(timeout=1)
                self.data_handler(data)
            except Empty:
                pass
            except Exception as e:
                print("Error:", e)
            sleep(0.1)

    def stop(self):
        self.running = False

    def connect_serial(self, baudrate=9600, data_callback=None):
        port_device = self.comboBox.currentData() if self.comboBox else None
        if not port_device:
            if self.serial_is_open():
                self.serial.stop()
                print("Serial disconnected.")
            else:
                print("No port selected. Nothing to disconnect.")
            return False
        
        if self.serial_is_open():
            self.serial.stop()
            return False

        callback = data_callback if data_callback else self.on_serial_data
        self.serial = SerialController(port_device, baudrate, callback)
        print(f"Serial connected on {port_device} at {baudrate} baud.")
        return True

    def refresh_comports(self):
        if not self.serial_is_open():
            if self.comboBox:
                self.comboBox.clear()
                ports = list_serial_ports()
                for port in ports:
                    if "COM" in port.description:
                        self.comboBox.addItem(port.description, port.device)

    def on_serial_data(self, data):
        self.data_queue.put(data)

    def serial_data_handler(self, data):
        print("Received data:", data)

    def write_data(self, data):
        if self.serial_is_open():
            self.serial.write_data(data)
        else:
            print("No serial connection available to send data.")

    def serial_is_open(self):
        return self.serial and self.serial.is_open()
