from app.qt_core import *
from GL_Factory_Interface_Design.widgets.ui_serial_connect_card import Ui_connectSerialCard
from GL_Factory_Interface_Design.widgets.ui_login_card import Ui_loginCard
from GL_Factory_Interface_Design.widgets.ui_factory_card import Ui_factoryCard
from GL_Factory_Interface_Design.widgets.ui_flags_manager_card import Ui_flagsManagerCard
from GL_Factory_Interface_Design.widgets.ui_gl_telco_card import Ui_gltelco_card

class ConnectSerialCardComponent(QWidget, Ui_connectSerialCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class LoginCardComponent(QWidget, Ui_loginCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)        

class factoryCardComponent(QWidget, Ui_factoryCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class flagsManagerCardComponent(QWidget, Ui_flagsManagerCard):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class GLTelcoCardComponent(QWidget, Ui_gltelco_card):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class configPage(QObject):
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

    def setup(self, parent):
        if self.is_active is False:
            self.is_active = True
            self.parent = parent
            self.ui = parent.ui

            # Ensure page_0 has a layout
            if not self.ui.page_0.layout():
                self.ui.page_0_layout = QVBoxLayout(self.ui.page_0)
                self.ui.page_0.setLayout(self.ui.page_0_layout)

            # Ensure page_0 has a layout
            if not self.ui.page_1.layout():
                self.ui.page_1_layout = QVBoxLayout(self.ui.page_1)
                self.ui.page_1.setLayout(self.ui.page_1_layout)

            self.ui.config_frame = QFrame()
            self.ui.config_frame_layout = QHBoxLayout(self.ui.config_frame)
            self.ui.config_frame_layout.setContentsMargins(0,50,50,0)
            self.ui.config_frame_layout.setSpacing(0)

            self.ui.factory_frame = QFrame()
            self.ui.factory_frame_layout = QHBoxLayout(self.ui.factory_frame)
            self.ui.factory_frame_layout.setContentsMargins(0,20,0,20)
            self.ui.factory_frame_layout.setSpacing(0)
            
            self.ui.cardUltrassom = factoryCardComponent()
            self.ui.factory_frame_layout.addWidget(self.ui.cardUltrassom, alignment=Qt.AlignCenter)
            self.ui.cardLaser = factoryCardComponent()
            self.ui.factory_frame_layout.addWidget(self.ui.cardLaser, alignment=Qt.AlignCenter)
            self.ui.cardShipment = factoryCardComponent()
            self.ui.factory_frame_layout.addWidget(self.ui.cardShipment, alignment=Qt.AlignCenter)
            self.ui.cardResetFlags = flagsManagerCardComponent()
            self.ui.factory_frame_layout.addWidget(self.ui.cardResetFlags, alignment=Qt.AlignCenter)

            # self.ui.cardLogin = LoginCardComponent()
            # self.ui.cardLogin.setMinimumWidth(350)
            # self.ui.cardLogin.setMaximumWidth(350)
            # self.ui.login_frame = QFrame(self.ui.config_frame)
            # self.ui.login_frame_layout = QVBoxLayout(self.ui.login_frame)
            # self.ui.login_frame_layout.setContentsMargins(0,50,0,50)
            # self.ui.login_frame_layout.setSpacing(0)
            # self.ui.login_frame_layout.addWidget(self.ui.cardLogin)

            self.ui.serialPrinterCard = ConnectSerialCardComponent()
            self.ui.serialPrinterCard.setMinimumWidth(300)
            self.ui.serialPrinterCard.setMaximumWidth(300)
            self.ui.serialPrinter_frame = QFrame(self.ui.config_frame)
            self.ui.serialPrinter_layout = QVBoxLayout(self.ui.serialPrinter_frame)
            self.ui.serialPrinter_layout.setContentsMargins(0,50,0,50)
            self.ui.serialPrinter_layout.setSpacing(0)
            self.ui.serialPrinter_layout.addWidget(self.ui.serialPrinterCard)

            self.ui.glTelcoCard = GLTelcoCardComponent()
            self.ui.glTelcoCard.setMinimumWidth(411)
            self.ui.glTelcoCard.setMaximumWidth(411)
            self.ui.glTelco_frame = QFrame(self.ui.config_frame)
            self.ui.glTelco_layout = QVBoxLayout(self.ui.glTelco_frame)
            self.ui.glTelco_layout.setContentsMargins(0,0,0,0)
            self.ui.glTelco_layout.setSpacing(0)
            self.ui.glTelco_layout.addWidget(self.ui.glTelcoCard)
            
            # self.ui.serialJigCard = ConnectSerialCardComponent()
            # self.ui.serialJigCard.setMinimumWidth(350)
            # self.ui.serialJigCard.setMaximumWidth(350)
            # self.ui.serialJig_frame = QFrame(self.ui.config_frame)
            # self.ui.serialJig_layout = QVBoxLayout(self.ui.serialJig_frame)
            # self.ui.serialJig_layout.setContentsMargins(0,50,0,50)
            # self.ui.serialJig_layout.setSpacing(0)
            # self.ui.serialJig_layout.addWidget(self.ui.serialJigCard)

            self.ui.config_frame_layout.addItem(QSpacerItem(25, 0, QSizePolicy.Fixed, QSizePolicy.Fixed))
            #self.ui.config_frame_layout.addWidget(self.ui.login_frame)
            self.ui.config_frame_layout.addWidget(self.ui.serialPrinter_frame)
            # self.ui.config_frame_layout.addWidget(self.ui.serialJig_frame)
            self.ui.config_frame_layout.addWidget(self.ui.glTelco_frame)

            self.ui.page_0.layout().addWidget(self.ui.config_frame)
            self.ui.page_1.layout().addWidget(self.ui.factory_frame)
            
       
config_page_instance = configPage()
    
