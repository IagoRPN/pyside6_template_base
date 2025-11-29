from qt_core import *
from gui.pages.ui_pages import Ui_application_pages

class UI_MainWindow(object):
    def setup_ui(self, parent):
        if not parent.objectName():
            parent.setObjectName("MainWndow")

        parent.resize(900, 600)
        parent.setMinimumSize(900, 600)
        parent.setMaximumSize(1200, 660)

        self.central_frame = QFrame()
        # self.central_frame.setStyleSheet("background-color: #10294a")

        self.main_layout = QHBoxLayout(self.central_frame)
        self.main_layout.setContentsMargins(0,0,0,0)
        self.main_layout.setSpacing(0)
        
        self.content = QFrame()
        # self.content.setStyleSheet("background-color: #10294a")

        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(0,0,0,0)
        self.content_layout.setSpacing(0)

        self.pages = QStackedWidget()
        # self.pages.setStyleSheet("font-size: 12pt; color: #f8f8f2")
        self.ui_pages = Ui_application_pages()
        self.ui_pages.setupUi(self.pages)
        self.pages.setCurrentWidget(self.ui_pages.page_1)
        
        self.ui_pages.bt_connect_serial.setText("DISCONNECTED")
        self.ui_pages.bt_refresh_serial.setText("REFRESH")
        self.ui_pages.bt_start.setText("START")
        self.ui_pages.bt_clean.setText("CLEAN")
        
        self.content_layout.addWidget(self.pages)
        self.main_layout.addWidget(self.content)

        parent.setCentralWidget(self.central_frame)
