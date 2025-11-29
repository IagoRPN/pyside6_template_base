# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pageswkKULv.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from app.qt_core import *


class Ui_application_pages(object):
    def setupUi(self, application_pages):
        if not application_pages.objectName():
            application_pages.setObjectName(u"application_pages")
        application_pages.resize(900, 600)
        application_pages.setMinimumSize(QSize(900, 600))
        application_pages.setMaximumSize(QSize(1200, 900))
        self.page_1 = QWidget()
        self.page_1.setObjectName(u"page_1")
        self.page_1.setMinimumSize(QSize(900, 540))
        self.page_1.setMaximumSize(QSize(1200, 660))
        self.horizontalLayout = QHBoxLayout(self.page_1)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame_1 = QFrame(self.page_1)
        self.frame_1.setObjectName(u"frame_1")
        self.frame_1.setMinimumSize(QSize(800, 500))
        self.frame_1.setMaximumSize(QSize(1100, 800))
        self.frame_1.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_1.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout = QGridLayout(self.frame_1)
        self.gridLayout.setObjectName(u"gridLayout")
        self.bt_refresh_serial = QPushButton(self.frame_1)
        self.bt_refresh_serial.setObjectName(u"bt_refresh_serial")
        self.bt_refresh_serial.setMinimumSize(QSize(120, 30))
        self.bt_refresh_serial.setMaximumSize(QSize(120, 30))

        self.gridLayout.addWidget(self.bt_refresh_serial, 2, 2, 1, 1)

        self.bt_connect_serial = QPushButton(self.frame_1)
        self.bt_connect_serial.setObjectName(u"bt_connect_serial")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bt_connect_serial.sizePolicy().hasHeightForWidth())
        self.bt_connect_serial.setSizePolicy(sizePolicy)
        self.bt_connect_serial.setMinimumSize(QSize(120, 30))
        self.bt_connect_serial.setMaximumSize(QSize(120, 30))

        self.gridLayout.addWidget(self.bt_connect_serial, 2, 4, 1, 1)

        self.bt_page_2 = QPushButton(self.frame_1)
        self.bt_page_2.setObjectName(u"bt_page_2")
        self.bt_page_2.setMinimumSize(QSize(120, 60))
        self.bt_page_2.setMaximumSize(QSize(120, 60))

        self.gridLayout.addWidget(self.bt_page_2, 0, 4, 1, 1)

        self.combo_box_comport = QComboBox(self.frame_1)
        self.combo_box_comport.setObjectName(u"combo_box_comport")
        sizePolicy.setHeightForWidth(self.combo_box_comport.sizePolicy().hasHeightForWidth())
        self.combo_box_comport.setSizePolicy(sizePolicy)
        self.combo_box_comport.setMinimumSize(QSize(300, 30))
        self.combo_box_comport.setMaximumSize(QSize(300, 30))

        self.gridLayout.addWidget(self.combo_box_comport, 2, 0, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 300, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 1, 2, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 300, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 3, 2, 1, 1)


        self.horizontalLayout.addWidget(self.frame_1)

        application_pages.addWidget(self.page_1)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.verticalLayout = QVBoxLayout(self.page_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame_2 = QFrame(self.page_2)
        self.frame_2.setObjectName(u"frame_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame_2.sizePolicy().hasHeightForWidth())
        self.frame_2.setSizePolicy(sizePolicy1)
        self.frame_2.setMinimumSize(QSize(800, 100))
        self.frame_2.setMaximumSize(QSize(1100, 100))
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.bt_start = QPushButton(self.frame_2)
        self.bt_start.setObjectName(u"bt_start")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.bt_start.sizePolicy().hasHeightForWidth())
        self.bt_start.setSizePolicy(sizePolicy2)
        self.bt_start.setMinimumSize(QSize(120, 60))
        self.bt_start.setMaximumSize(QSize(120, 60))

        self.horizontalLayout_3.addWidget(self.bt_start)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)

        self.bt_clean = QPushButton(self.frame_2)
        self.bt_clean.setObjectName(u"bt_clean")
        sizePolicy2.setHeightForWidth(self.bt_clean.sizePolicy().hasHeightForWidth())
        self.bt_clean.setSizePolicy(sizePolicy2)
        self.bt_clean.setMinimumSize(QSize(120, 60))
        self.bt_clean.setMaximumSize(QSize(120, 60))

        self.horizontalLayout_3.addWidget(self.bt_clean)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_4)

        self.bt_page_1 = QPushButton(self.frame_2)
        self.bt_page_1.setObjectName(u"bt_page_1")
        self.bt_page_1.setMinimumSize(QSize(120, 60))
        self.bt_page_1.setMaximumSize(QSize(120, 60))

        self.horizontalLayout_3.addWidget(self.bt_page_1)


        self.verticalLayout.addWidget(self.frame_2)

        self.frame = QFrame(self.page_2)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(800, 500))
        self.frame.setMaximumSize(QSize(1100, 1200))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.textBrowser = QTextBrowser(self.frame)
        self.textBrowser.setObjectName(u"textBrowser")

        self.horizontalLayout_2.addWidget(self.textBrowser)


        self.verticalLayout.addWidget(self.frame)

        application_pages.addWidget(self.page_2)

        self.retranslateUi(application_pages)

        application_pages.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(application_pages)
    # setupUi

    def retranslateUi(self, application_pages):
        application_pages.setWindowTitle(QCoreApplication.translate("application_pages", u"StackedWidget", None))
        self.bt_refresh_serial.setText(QCoreApplication.translate("application_pages", u"PushButton", None))
        self.bt_connect_serial.setText(QCoreApplication.translate("application_pages", u"PushButton", None))
        self.bt_page_2.setText(QCoreApplication.translate("application_pages", u"PAGE 2", None))
        self.bt_start.setText(QCoreApplication.translate("application_pages", u"START", None))
        self.bt_clean.setText(QCoreApplication.translate("application_pages", u"CLEAN", None))
        self.bt_page_1.setText(QCoreApplication.translate("application_pages", u"PAGE 1", None))
    # retranslateUi

