# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main_windowJrKFjX.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QMenu, QMenuBar, QSizePolicy,
    QStackedWidget, QTextEdit, QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(971, 692)
        icon = QIcon()
        icon.addFile(u":/icons/arrow_down.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setStyleSheet(u"")
        MainWindow.setIconSize(QSize(40, 40))
        self.actionPartNumber = QAction(MainWindow)
        self.actionPartNumber.setObjectName(u"actionPartNumber")
        self.actionFile = QAction(MainWindow)
        self.actionFile.setObjectName(u"actionFile")
        self.actionImport = QAction(MainWindow)
        self.actionImport.setObjectName(u"actionImport")
        self.action_3 = QAction(MainWindow)
        self.action_3.setObjectName(u"action_3")
        self.actionDebug = QAction(MainWindow)
        self.actionDebug.setObjectName(u"actionDebug")
        self.actionDebug.setCheckable(True)
        self.action_4 = QAction(MainWindow)
        self.action_4.setObjectName(u"action_4")
        self.action_4.setEnabled(True)
        self.actionImportFile = QAction(MainWindow)
        self.actionImportFile.setObjectName(u"actionImportFile")
        self.actionPart_Number = QAction(MainWindow)
        self.actionPart_Number.setObjectName(u"actionPart_Number")
        self.actionEtiqueta = QAction(MainWindow)
        self.actionEtiqueta.setObjectName(u"actionEtiqueta")
        self.actionFirmware = QAction(MainWindow)
        self.actionFirmware.setObjectName(u"actionFirmware")
        self.actionTeste_Firmware = QAction(MainWindow)
        self.actionTeste_Firmware.setObjectName(u"actionTeste_Firmware")
        self.actionEnable_Debug = QAction(MainWindow)
        self.actionEnable_Debug.setObjectName(u"actionEnable_Debug")
        self.actionEnable_Debug.setCheckable(True)
        self.actionEnable_Debug.setChecked(True)
        self.actionFirmwareImport = QAction(MainWindow)
        self.actionFirmwareImport.setObjectName(u"actionFirmwareImport")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.pages = QStackedWidget(self.centralwidget)
        self.pages.setObjectName(u"pages")
        self.page_0 = QWidget()
        self.page_0.setObjectName(u"page_0")
        self.horizontalLayout_11 = QHBoxLayout(self.page_0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.pages.addWidget(self.page_0)
        self.page_1 = QWidget()
        self.page_1.setObjectName(u"page_1")
        self.pages.addWidget(self.page_1)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.verticalLayout_3 = QVBoxLayout(self.page_2)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.pages.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.pages.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.pages.addWidget(self.page_4)
        self.page_5 = QWidget()
        self.page_5.setObjectName(u"page_5")
        self.pages.addWidget(self.page_5)
        self.page_6 = QWidget()
        self.page_6.setObjectName(u"page_6")
        self.pages.addWidget(self.page_6)
        self.page_7 = QWidget()
        self.page_7.setObjectName(u"page_7")
        self.pages.addWidget(self.page_7)
        self.page_10 = QWidget()
        self.page_10.setObjectName(u"page_10")
        self.pages.addWidget(self.page_10)
        self.page_8 = QWidget()
        self.page_8.setObjectName(u"page_8")
        self.pages.addWidget(self.page_8)
        self.page_9 = QWidget()
        self.page_9.setObjectName(u"page_9")
        self.pages.addWidget(self.page_9)

        self.verticalLayout.addWidget(self.pages)

        self.debugView = QWidget(self.centralwidget)
        self.debugView.setObjectName(u"debugView")
        self.debugView.setMaximumSize(QSize(16777215, 200))
        self.horizontalLayout_3 = QHBoxLayout(self.debugView)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.mainFrameDebug = QFrame(self.debugView)
        self.mainFrameDebug.setObjectName(u"mainFrameDebug")
        self.mainFrameDebug.setMinimumSize(QSize(0, 100))
        self.mainFrameDebug.setStyleSheet(u"")
        self.mainFrameDebug.setFrameShape(QFrame.Shape.StyledPanel)
        self.mainFrameDebug.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.mainFrameDebug)
        self.horizontalLayout_4.setSpacing(10)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(5, 0, 5, 0)
        self.frameDebug = QFrame(self.mainFrameDebug)
        self.frameDebug.setObjectName(u"frameDebug")
        self.frameDebug.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameDebug.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frameDebug)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(5, 5, 5, 5)
        self.debug = QTextEdit(self.frameDebug)
        self.debug.setObjectName(u"debug")
        self.debug.setStyleSheet(u"")

        self.horizontalLayout_6.addWidget(self.debug)


        self.horizontalLayout_4.addWidget(self.frameDebug)

        self.frameDebugCmd = QFrame(self.mainFrameDebug)
        self.frameDebugCmd.setObjectName(u"frameDebugCmd")
        self.frameDebugCmd.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameDebugCmd.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frameDebugCmd)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(5, 5, 5, 5)
        self.debug_cmd = QTextEdit(self.frameDebugCmd)
        self.debug_cmd.setObjectName(u"debug_cmd")

        self.horizontalLayout_7.addWidget(self.debug_cmd)


        self.horizontalLayout_4.addWidget(self.frameDebugCmd)


        self.horizontalLayout_3.addWidget(self.mainFrameDebug)


        self.verticalLayout.addWidget(self.debugView)

        self.frameBottomBar = QFrame(self.centralwidget)
        self.frameBottomBar.setObjectName(u"frameBottomBar")
        self.frameBottomBar.setMinimumSize(QSize(0, 50))
        self.frameBottomBar.setMaximumSize(QSize(16777215, 50))
        self.frameBottomBar.setAutoFillBackground(False)
        self.frameBottomBar.setFrameShape(QFrame.Shape.StyledPanel)
        self.frameBottomBar.setFrameShadow(QFrame.Shadow.Raised)
        self.frameBottomBar.setLineWidth(0)
        self.horizontalLayout_2 = QHBoxLayout(self.frameBottomBar)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(10, 0, 10, 0)
        self.labelOwner = QLabel(self.frameBottomBar)
        self.labelOwner.setObjectName(u"labelOwner")
        self.labelOwner.setAutoFillBackground(False)

        self.horizontalLayout_2.addWidget(self.labelOwner)

        self.labelYear = QLabel(self.frameBottomBar)
        self.labelYear.setObjectName(u"labelYear")
        self.labelYear.setAutoFillBackground(False)
        self.labelYear.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.labelYear)


        self.verticalLayout.addWidget(self.frameBottomBar)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 971, 33))
        self.menubar.setMinimumSize(QSize(200, 30))
        self.menubar.setAutoFillBackground(False)
        self.menuConfig = QMenu(self.menubar)
        self.menuConfig.setObjectName(u"menuConfig")
        self.menuImport = QMenu(self.menuConfig)
        self.menuImport.setObjectName(u"menuImport")
        self.menuDebug = QMenu(self.menuConfig)
        self.menuDebug.setObjectName(u"menuDebug")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuConfig.menuAction())
        self.menuConfig.addAction(self.menuImport.menuAction())
        self.menuConfig.addAction(self.menuDebug.menuAction())
        self.menuImport.addAction(self.actionEtiqueta)
        self.menuImport.addAction(self.actionFirmwareImport)
        self.menuDebug.addAction(self.actionEnable_Debug)

        self.retranslateUi(MainWindow)

        self.pages.setCurrentIndex(4)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Printer Interface", None))
        self.actionPartNumber.setText(QCoreApplication.translate("MainWindow", u"Part Number", None))
        self.actionFile.setText(QCoreApplication.translate("MainWindow", u"Import", None))
        self.actionImport.setText(QCoreApplication.translate("MainWindow", u"Import", None))
        self.action_3.setText(QCoreApplication.translate("MainWindow", u"Import", None))
        self.actionDebug.setText(QCoreApplication.translate("MainWindow", u"Debug", None))
        self.action_4.setText(QCoreApplication.translate("MainWindow", u"Import", None))
        self.actionImportFile.setText(QCoreApplication.translate("MainWindow", u"Import", None))
        self.actionPart_Number.setText(QCoreApplication.translate("MainWindow", u"Part Number", None))
        self.actionEtiqueta.setText(QCoreApplication.translate("MainWindow", u"Etiqueta", None))
        self.actionFirmware.setText(QCoreApplication.translate("MainWindow", u"Release Firmware", None))
        self.actionTeste_Firmware.setText(QCoreApplication.translate("MainWindow", u"Teste Firmware", None))
        self.actionEnable_Debug.setText(QCoreApplication.translate("MainWindow", u"Enable Debug", None))
        self.actionFirmwareImport.setText(QCoreApplication.translate("MainWindow", u"Firmware", None))
        self.labelOwner.setText(QCoreApplication.translate("MainWindow", u"Desenvolvido por Group Link", None))
        self.labelYear.setText(QCoreApplication.translate("MainWindow", u"2025", None))
        self.menuConfig.setTitle(QCoreApplication.translate("MainWindow", u"Config", None))
        self.menuImport.setTitle(QCoreApplication.translate("MainWindow", u"Import", None))
        self.menuDebug.setTitle(QCoreApplication.translate("MainWindow", u"Debug", None))
    # retranslateUi

