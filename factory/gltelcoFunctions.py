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
from app.scanFunctions import *
from gl_server_http_api.device_register_functions import *
from app.outputfileHandler import *

class gltelcoManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(gltelcoManager, cls).__new__(cls)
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

            self.lineEditInput = self.ui.glTelcoCard.lineEditDeviceIDGLtelco
            self.button = self.ui.glTelcoCard.btConfirmarGLtelco

            self.button.clicked.connect(self.send_device_id)


            
            self.awaiting_message = message_emitter.awaiting
            self.print_message = message_emitter.print
            self.unlock_message = app_functions_emitter.unlock
            self.page_handler = app_functions_emitter.page
            self.debug_message = app_functions_emitter.debug


    def send_device_id(self):
        device_id = self.lineEditInput.text()
        if device_id:
            scan_handler = serialScanHandler()
            scan_handler.setup(self.parent)
            # Here you would send the data to the appropriate handler or API
            scan_handler.send_device_id_filter(device=device_id)
            print(f"GL Telco Device ID sent: {device_id}")
            

        else:
            print("Please enter a valid GL Telco Device ID.")

gl_telco_manager = gltelcoManager()