import os
import json
from app.qt_core import *
from app.app_functions import *
from GL_Factory_Interface_Design.widgets.ui_serial_connect_card import Ui_connectSerialCard
from GL_Factory_Interface_Design.widgets.ui_login_card import Ui_loginCard
from GL_Factory_Interface_Design.widgets.ui_factory_card import Ui_factoryCard
from GL_Factory_Interface_Design.widgets.ui_flags_manager_card import Ui_flagsManagerCard
from app.serialFunctions import SerialHandler

class ConnectSerialCardComponent(QWidget, Ui_connectSerialCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class flagsManagerCardComponent(QWidget, Ui_flagsManagerCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class weighingFunctions(QObject):
    _instance = None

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
        self.is_active = False
        self.serialBalance1 = None
        self.serialBalance2 = None

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.parent = parent
            self.ui = parent.ui

            self.page = self.parent.page_weighing

            # Ensure page_0 has a layout
            if not self.page.layout():
                self.ui.page_layout = QVBoxLayout(self.page)
                self.page.setLayout(self.ui.page_layout)

            self.ui.config_frame = QFrame()
            self.ui.config_frame_layout = QHBoxLayout(self.ui.config_frame)
            self.ui.config_frame_layout.setContentsMargins(50,50,50,50)
            self.ui.config_frame_layout.setSpacing(20)

            self.ui.serialBalanceCard_1 = ConnectSerialCardComponent()
            self.ui.serialBalanceCard_1.setMinimumWidth(350)
            self.ui.serialBalanceCard_1.setMaximumWidth(350)
            self.ui.serialBalanceCard_1_frame = QFrame(self.ui.config_frame)
            self.ui.serialBalanceCard_1_layout = QVBoxLayout(self.ui.serialBalanceCard_1_frame)
            self.ui.serialBalanceCard_1_layout.setContentsMargins(0,50,0,50)
            self.ui.serialBalanceCard_1_layout.setSpacing(0)
            self.ui.serialBalanceCard_1_layout.addWidget(self.ui.serialBalanceCard_1)

            self.ui.serialBalanceCard_2 = ConnectSerialCardComponent()
            self.ui.serialBalanceCard_2.setMinimumWidth(350)
            self.ui.serialBalanceCard_2.setMaximumWidth(350)
            self.ui.serialBalanceCard_2_frame = QFrame(self.ui.config_frame)
            self.ui.serialBalanceCard_2_layout = QVBoxLayout(self.ui.serialBalanceCard_2_frame)
            self.ui.serialBalanceCard_2_layout.setContentsMargins(0,50,0,50)
            self.ui.serialBalanceCard_2_layout.setSpacing(0)
            self.ui.serialBalanceCard_2_layout.addWidget(self.ui.serialBalanceCard_2)
            self.ui.config_frame_layout.addItem(QSpacerItem(50, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
            self.ui.config_frame_layout.addWidget(self.ui.serialBalanceCard_1_frame)
            self.ui.config_frame_layout.addWidget(self.ui.serialBalanceCard_2_frame)
            self.ui.config_frame_layout.addItem(QSpacerItem(50, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))

            self.page.layout().addWidget(self.ui.config_frame)

            self.comboBox_1 = self.ui.serialBalanceCard_1.comboBoxSerial
            self.btConnect_1 = self.ui.serialBalanceCard_1.btSerialConnect
            self.btRefresh_1 = self.ui.serialBalanceCard_1.btSerialRefresh
            self.btTest_1 = self.ui.serialBalanceCard_1.btSerialTest
            self.labelConnection_1 = self.ui.serialBalanceCard_1.labelSerialConnect

            self.labelConnection_1.setText("Balance 1")
            self.serial_balance_1_handler = SerialHandler(serialController=self.serialBalance1, comboBox=self.comboBox_1, data_handler=self.balance_1_serial_data_handler)
            self.serial_balance_1_handler.start()
            self.serial_balance_1_handler.refresh_comports()
            self.btConnect_1.clicked.connect(self.connectBalance1)
            self.btRefresh_1.clicked.connect(self.serial_balance_1_handler.refresh_comports)
            self.btTest_1.clicked.connect(self.test_balance_1)

            self.comboBox_2 = self.ui.serialBalanceCard_2.comboBoxSerial
            self.btConnect_2 = self.ui.serialBalanceCard_2.btSerialConnect
            self.btRefresh_2 = self.ui.serialBalanceCard_2.btSerialRefresh
            self.btTest_2 = self.ui.serialBalanceCard_2.btSerialTest
            self.labelConnection_2 = self.ui.serialBalanceCard_2.labelSerialConnect
            self.btTest_2.clicked.connect(self.test_balance_2)

            self.labelConnection_2.setText("Balance 2")
            self.serial_balance_2_handler = SerialHandler(serialController=self.serialBalance2, comboBox=self.comboBox_2, data_handler=self.balance_2_serial_data_handler)
            self.serial_balance_2_handler.start()
            self.serial_balance_2_handler.refresh_comports()
            self.btConnect_2.clicked.connect(self.connectBalance2)
            self.btRefresh_2.clicked.connect(self.serial_balance_2_handler.refresh_comports)

            self.debug_message = app_functions_emitter.debug

        self.ui.labelPageName.setText("Pesagem")


    def balance_1_serial_data_handler(self, data):
        try:
            print("Balance 1 data received for debug handler:", data)
        except Exception as e:
            print("Data handler error:", e)

    def connectBalance1(self):
        if self.serial_balance_1_handler.connect_serial(baudrate=9600):
            self.comboBox_1.setDisabled(True)
            updateButtonStyle(self.btConnect_1, "CONNECTED", True)
        else:
            self.comboBox_1.setDisabled(False)
            updateButtonStyle(self.btConnect_1, "DISCONNECTED", False)

    def test_balance_1(self, data):
        data = "Balance 1\r\n"
        self.serial_balance_1_handler.write_data(data)

    def serial_balance_1_status(self):
        return self.serial_balance_1_handler.serial_is_open()            

    def balance_2_serial_data_handler(self, data):
        try:
            print("Balance 2 data received for debug handler:", data)
        except Exception as e:
            print("Data handler error:", e)

    def connectBalance2(self):
        if self.serial_balance_2_handler.connect_serial(baudrate=9600):
            self.comboBox_2.setDisabled(True)
            updateButtonStyle(self.btConnect_2, "CONNECTED", True)
        else:
            self.comboBox_2.setDisabled(False)
            updateButtonStyle(self.btConnect_2, "DISCONNECTED", False)

    def test_balance_2(self, data):
        data = "Balance 2\r\n"
        self.serial_balance_2_handler.write_data(data)

    def serial_balance_2_status(self):
        return self.serial_balance_2_handler.serial_is_open()
    
weighing_functions = weighingFunctions()
                