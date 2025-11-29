# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'factory_cardzKUbNq.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_factoryCard(object):
    def setupUi(self, factoryCard):
        if not factoryCard.objectName():
            factoryCard.setObjectName(u"factoryCard")
        factoryCard.resize(812, 628)
        factoryCard.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.horizontalLayout = QHBoxLayout(factoryCard)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(factoryCard)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(500, 0))
        self.frame.setMaximumSize(QSize(800, 800))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setSpacing(10)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(20, 20, 20, 20)
        self.groupBox_2 = QGroupBox(self.frame)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMinimumSize(QSize(0, 70))
        self.groupBox_2.setMaximumSize(QSize(16777215, 70))
        self.groupBox_2.setAutoFillBackground(True)
        self.groupBox_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.horizontalLayout_2 = QHBoxLayout(self.groupBox_2)
        self.horizontalLayout_2.setSpacing(10)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.lineEdit = QLineEdit(self.groupBox_2)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(0, 40))
        self.lineEdit.setMaximumSize(QSize(16777215, 60))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.lineEdit.setFont(font)
        self.lineEdit.setAutoFillBackground(True)
        self.lineEdit.setStyleSheet(u"")
        self.lineEdit.setEchoMode(QLineEdit.EchoMode.Normal)
        self.lineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lineEdit)

        self.bt_1 = QPushButton(self.groupBox_2)
        self.bt_1.setObjectName(u"bt_1")
        self.bt_1.setMinimumSize(QSize(60, 60))
        self.bt_1.setMaximumSize(QSize(60, 60))
        font1 = QFont()
        font1.setPointSize(14)
        font1.setBold(True)
        self.bt_1.setFont(font1)
        self.bt_1.setAutoFillBackground(True)
        self.bt_1.setStyleSheet(u"")

        self.horizontalLayout_2.addWidget(self.bt_1)


        self.verticalLayout_2.addWidget(self.groupBox_2)

        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(0, 200))
        font2 = QFont()
        font2.setPointSize(17)
        font2.setBold(True)
        self.label.setFont(font2)
        self.label.setAutoFillBackground(True)
        self.label.setStyleSheet(u"")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setWordWrap(True)

        self.verticalLayout_2.addWidget(self.label)

        self.bt_2 = QPushButton(self.frame)
        self.bt_2.setObjectName(u"bt_2")
        self.bt_2.setMinimumSize(QSize(0, 60))
        self.bt_2.setMaximumSize(QSize(16777215, 60))
        self.bt_2.setFont(font1)
        self.bt_2.setAutoFillBackground(True)
        self.bt_2.setStyleSheet(u"")

        self.verticalLayout_2.addWidget(self.bt_2)


        self.horizontalLayout.addWidget(self.frame)

        self.verticalSpacer = QSpacerItem(0, 625, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.horizontalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(factoryCard)

        QMetaObject.connectSlotsByName(factoryCard)
    # setupUi

    def retranslateUi(self, factoryCard):
        factoryCard.setWindowTitle(QCoreApplication.translate("factoryCard", u"Form", None))
        self.groupBox_2.setTitle("")
        self.bt_1.setText(QCoreApplication.translate("factoryCard", u"R", None))
        self.label.setText("")
        self.bt_2.setText("")
    # retranslateUi

