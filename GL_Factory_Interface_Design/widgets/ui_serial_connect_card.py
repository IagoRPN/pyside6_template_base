# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'serial_connect_cardZvTIbP.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGroupBox,
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_connectSerialCard(object):
    def setupUi(self, connectSerialCard):
        if not connectSerialCard.objectName():
            connectSerialCard.setObjectName(u"connectSerialCard")
        connectSerialCard.resize(50, 50)
        self.horizontalLayout = QHBoxLayout(connectSerialCard)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(connectSerialCard)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.labelSerialConnect = QLabel(self.frame)
        self.labelSerialConnect.setObjectName(u"labelSerialConnect")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelSerialConnect.setFont(font)

        self.verticalLayout.addWidget(self.labelSerialConnect)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_5)

        self.groupBox = QGroupBox(self.frame)
        self.groupBox.setObjectName(u"groupBox")
        self.horizontalLayout_4 = QHBoxLayout(self.groupBox)
        self.horizontalLayout_4.setSpacing(5)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 20)
        self.comboBoxSerial = QComboBox(self.groupBox)
        self.comboBoxSerial.setObjectName(u"comboBoxSerial")
        self.comboBoxSerial.setMinimumSize(QSize(0, 50))
        self.comboBoxSerial.setMaximumSize(QSize(300, 100))
        font1 = QFont()
        font1.setPointSize(9)
        font1.setBold(True)
        self.comboBoxSerial.setFont(font1)
        self.comboBoxSerial.setEditable(False)

        self.horizontalLayout_4.addWidget(self.comboBoxSerial)

        self.btSerialTest = QPushButton(self.groupBox)
        self.btSerialTest.setObjectName(u"btSerialTest")
        self.btSerialTest.setMinimumSize(QSize(50, 50))
        self.btSerialTest.setMaximumSize(QSize(50, 50))
        self.btSerialTest.setFont(font)

        self.horizontalLayout_4.addWidget(self.btSerialTest)

        self.btSerialRefresh = QPushButton(self.groupBox)
        self.btSerialRefresh.setObjectName(u"btSerialRefresh")
        self.btSerialRefresh.setMinimumSize(QSize(50, 50))
        self.btSerialRefresh.setMaximumSize(QSize(50, 50))
        self.btSerialRefresh.setFont(font)

        self.horizontalLayout_4.addWidget(self.btSerialRefresh)


        self.verticalLayout.addWidget(self.groupBox)

        self.btSerialConnect = QPushButton(self.frame)
        self.btSerialConnect.setObjectName(u"btSerialConnect")
        self.btSerialConnect.setMinimumSize(QSize(0, 60))
        self.btSerialConnect.setMaximumSize(QSize(16777215, 60))
        self.btSerialConnect.setFont(font)

        self.verticalLayout.addWidget(self.btSerialConnect)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_4)


        self.horizontalLayout.addWidget(self.frame)


        self.retranslateUi(connectSerialCard)

        QMetaObject.connectSlotsByName(connectSerialCard)
    # setupUi

    def retranslateUi(self, connectSerialCard):
        connectSerialCard.setWindowTitle(QCoreApplication.translate("connectSerialCard", u"Form", None))
        self.labelSerialConnect.setText(QCoreApplication.translate("connectSerialCard", u"Serial", None))
        self.groupBox.setTitle("")
        self.comboBoxSerial.setPlaceholderText(QCoreApplication.translate("connectSerialCard", u"Selecione a porta COM da impressora", None))
        self.btSerialTest.setText(QCoreApplication.translate("connectSerialCard", u"T", None))
        self.btSerialRefresh.setText(QCoreApplication.translate("connectSerialCard", u"R", None))
        self.btSerialConnect.setText(QCoreApplication.translate("connectSerialCard", u"CONNECT", None))
    # retranslateUi

