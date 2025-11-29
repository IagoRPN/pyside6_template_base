import os
import json
from app.qt_core import *
from app.section_functions import *
from app.serialPrinterFunctions import *
from app.serialJigFunctions import *
from app.scanFunctions import *
from GL_Factory_Interface_Design.windows.ui_main_window import Ui_MainWindow
from GL_Factory_Interface_Design.pages.ui_config_page import configPage
from factory.ultrassomLabelFunctions import *
from factory.laserMarkFunctions import *
from factory.shipmentFunctions import *
from factory.resetFlagFunctions import *
from factory.weighingFunctions import * 
from factory.gltelcoFunctions import *
from app.app_functions import *
#from jig.mechanical_water_functions import *
#from jig.utilities_water_functions import *
#from jig.mechanical_water_repair_functions import *
#from jig.manufacture_register_search_functions import *
from GL_Factory_Interface_Design.pages.ui_config_page import config_page_instance

class MainWindow(QMainWindow):
    version = "1.2.0"

    def __init__(self):
        super().__init__()

        # SETUP MAIN WINDOW
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # Set minimum window size
        self.setMinimumSize(800, 800)
        self.resize(80, 800)

        # page buttons
        #self.ui.btConfigPage.clicked.connect(self.page_handler)
        # self.ui.btUltrassomLabelPage.clicked.connect(self.page_handler)
        # self.ui.btLaserMarkPage.clicked.connect(self.page_handler)
        # self.ui.btShipmentPage.clicked.connect(self.page_handler)
        # self.ui.btResetFlagsPage.clicked.connect(self.page_handler)
        # self.ui.btBalancePage.clicked.connect(self.page_handler)
        # self.ui.btRepairPage.clicked.connect(self.page_handler)
        # self.ui.btJigPage.clicked.connect(self.page_handler)
        # self.ui.btSearchPage.clicked.connect(self.page_handler) 

        # menu actions
        self.ui.actionEtiqueta.triggered.connect(self.action_handler)
        self.ui.actionFirmwareImport.triggered.connect(self.action_handler)
        self.ui.actionEnable_Debug.triggered.connect(self.action_handler)

        # Get the login page widget (usually index 0)
        self.page_login = self.ui.pages.findChild(QWidget, "page_0")
        self.page_factory = self.ui.pages.findChild(QWidget, "page_1")
        self.page_mechanical_water_jig = self.ui.pages.findChild(QWidget, "page_2")
        self.page_utilities_water_jig = self.ui.pages.findChild(QWidget, "page_3")
        self.page_repair = self.ui.pages.findChild(QWidget, "page_4")
        self.page_weighing = self.ui.pages.findChild(QWidget, "page_5")
        self.page_search = self.ui.pages.findChild(QWidget, "page_6")

        app_functions_emitter.setup(self)

        config_page_instance.setup(self)

        login_manager.setup(self)
        # serial_printer_worker.setup(self)
        serial_jig_worker.setup(self)
        serial_scan_worker.setup(self)

        # self.ui.wifiStatus.setDisabled(bool(True))
        # self.ui.printerStatus.setDisabled(bool(True))
        # self.ui.jigStatus.setDisabled(bool(True))

        self.debug_message = app_functions_emitter.debug
        self.popup = popup_message_emitter.send
        self.popup_with_response = popup_message_emitter.popup_with_response_handler
        
        # self.ui.labelPageName.setText("Pagina de configuração")
        self.ui.pages.setCurrentWidget(self.page_login)
        self.setWindowTitle(f"GL Serial Interface v{self.version}")
        
        self.ui.actionEnable_Debug.setChecked(False)
        self.ui.debugView.hide()
        self.ui.glTelcoCard.hide()
        self.show()

    def page_handler(self):
        if page_state_manager.get_page_error_flag():
            print("Handle error before change page.")
            return
        org_id = login_manager.login_dict.get("org_id", 0)
        login_required = [self.ui.btUltrassomLabelPage, self.ui.btLaserMarkPage, self.ui.btShipmentPage, self.ui.btResetFlagsPage, self.ui.btJigPage, self.ui.btBalancePage, self.ui.btRepairPage, self.ui.btSearchPage]
        printer_required = [self.ui.btUltrassomLabelPage, self.ui.btLaserMarkPage, self.ui.btJigPage]
        jig_required = [self.ui.btJigPage, self.ui.btRepairPage]
        permission_required = [self.ui.btResetFlagsPage]

        sender = self.sender()
        if org_id != 1 and sender in permission_required:
            print("Permission denied to access this section.")
            self.popup("", self, "Você não tem permissão para acessar esta seção.")
            return
        
        if sender in login_required and not self.ui.wifiStatus.isEnabled():
            print("Login required to access this section.")
            self.popup("", self, "Verifique a conexão Wi-Fi e faça o login.")
            return

        if sender in printer_required and not self.ui.printerStatus.isEnabled():
            self.popup("", self, "Verifique a conexão com a impressora.")
            print("Printer connection required to access this section.")
            return

        if sender in jig_required and not self.ui.jigStatus.isEnabled():
            self.popup("", self, "Verifique a conexão com o jig de Teste.")
            print("Jig connection required to access this section.")
            return

        self.ui.cardUltrassom.hide()
        self.ui.cardLaser.hide()
        self.ui.cardShipment.hide()
        self.ui.cardResetFlags.hide()
        

        if sender == self.ui.btConfigPage:
            page_state_manager.set_active_page("login_page_label")
            self.ui.labelPageName.setText("Pagina inicial")
            self.ui.pages.setCurrentWidget(self.page_login)
  
        else:
            self.debug_message("Unknown model for jig setup.")


    def action_handler(self):
        if self.sender() == self.ui.actionEtiqueta:
            import_print_label(self)
        
        if self.sender() == self.ui.actionFirmwareImport:
            import_firmware_file(self)

        if self.sender() == self.ui.actionEnable_Debug:
            if self.ui.actionEnable_Debug.isChecked():
                self.ui.debugView.show()
                print("Debug Enabled")
            else:
                self.ui.debugView.hide()
                print("Debug Disabled")
    
    def closeEvent(self, event):
        """
        Gracefully stop/cleanup all running threads and timers before closing the application.
        """
        # Stop mechanical water manager timers/threads
        try:
            from jig.mechanical_water_functions import jig_mechanical_water_manager
            if jig_mechanical_water_manager is not None:
                if getattr(jig_mechanical_water_manager, 'stop_timer_thread', None):
                    jig_mechanical_water_manager.stop_timer_thread()
                if getattr(jig_mechanical_water_manager, 'stop_timeout_thread', None):
                    jig_mechanical_water_manager.stop_timeout_thread()
        except Exception as e:
            print(f"Error stopping mechanical water manager threads: {e}")

        # Stop serial printer worker thread
        try:
            from app.serialPrinterFunctions import serial_printer_worker
            if serial_printer_worker is not None:
                if getattr(serial_printer_worker, 'stop', None):
                    serial_printer_worker.stop()
                handler = getattr(serial_printer_worker, 'serial_handler', None)
                if handler is not None and getattr(handler, 'stop', None):
                    handler.stop()
        except Exception as e:
            print(f"Error stopping serial printer worker: {e}")

        try:
            from app.scanFunctions import serial_scan_worker
            if serial_scan_worker is not None:
                if getattr(serial_scan_worker, 'stop', None):
                    serial_scan_worker.stop()
                handler = getattr(serial_scan_worker, 'serial_handler', None)
                if handler is not None and getattr(handler, 'stop', None):
                    handler.stop()
        except Exception as e:
            print(f"Error stopping serial printer worker: {e}")

        # Stop serial jig worker thread
        try:
            from app.serialJigFunctions import serial_jig_worker
            if serial_jig_worker is not None:
                if getattr(serial_jig_worker, 'stop', None):
                    serial_jig_worker.stop()
                handler = getattr(serial_jig_worker, 'serial_handler', None)
                if handler is not None and getattr(handler, 'stop', None):
                    handler.stop()
        except Exception as e:
            print(f"Error stopping serial jig worker: {e}")

        # Stop any other managers with threads (add as needed)
        try:
            from factory.ultrassomLabelFunctions import ultrassom_label
            if ultrassom_label is not None and getattr(ultrassom_label, 'stop_threads', None):
                ultrassom_label.stop_threads()
        except Exception as e:
            print(f"Error stopping ultrassom label threads: {e}")

        # Add more cleanup as needed for other threaded managers

        # Call the base class closeEvent to ensure normal closing
        super().closeEvent(event)
