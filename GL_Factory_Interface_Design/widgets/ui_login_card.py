# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_cardDgTSAI.ui'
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

class Ui_loginCard(object):
    def setupUi(self, loginCard):
        if not loginCard.objectName():
            loginCard.setObjectName(u"loginCard")
        loginCard.resize(300, 375)
        self.horizontalLayout = QHBoxLayout(loginCard)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(loginCard)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.labelLogin = QLabel(self.frame)
        self.labelLogin.setObjectName(u"labelLogin")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelLogin.setFont(font)

        self.verticalLayout.addWidget(self.labelLogin)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.lineEditUser = QLineEdit(self.frame)
        self.lineEditUser.setObjectName(u"lineEditUser")
        self.lineEditUser.setEnabled(True)
        self.lineEditUser.setMinimumSize(QSize(0, 50))
        self.lineEditUser.setMaximumSize(QSize(16777215, 50))
        self.lineEditUser.setFont(font)
        self.lineEditUser.setAutoFillBackground(False)
        self.lineEditUser.setStyleSheet(u"")
        self.lineEditUser.setInputMask(u"")
        self.lineEditUser.setFrame(True)

        self.verticalLayout.addWidget(self.lineEditUser)

        self.lineEditPassword = QLineEdit(self.frame)
        self.lineEditPassword.setObjectName(u"lineEditPassword")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lineEditPassword.sizePolicy().hasHeightForWidth())
        self.lineEditPassword.setSizePolicy(sizePolicy)
        self.lineEditPassword.setMinimumSize(QSize(0, 50))
        self.lineEditPassword.setMaximumSize(QSize(16777215, 50))
        self.lineEditPassword.setFont(font)
        self.lineEditPassword.setAutoFillBackground(False)
        self.lineEditPassword.setStyleSheet(u"")
        self.lineEditPassword.setFrame(True)
        self.lineEditPassword.setEchoMode(QLineEdit.EchoMode.Password)

        self.verticalLayout.addWidget(self.lineEditPassword)

        self.groupBox_8 = QGroupBox(self.frame)
        self.groupBox_8.setObjectName(u"groupBox_8")
        self.verticalLayout_12 = QVBoxLayout(self.groupBox_8)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 20, 0, 0)
        self.btLogin = QPushButton(self.groupBox_8)
        self.btLogin.setObjectName(u"btLogin")
        self.btLogin.setMinimumSize(QSize(0, 60))
        self.btLogin.setMaximumSize(QSize(16777215, 60))
        self.btLogin.setFont(font)
        self.btLogin.setAutoFillBackground(False)

        self.verticalLayout_12.addWidget(self.btLogin)


        self.verticalLayout.addWidget(self.groupBox_8)

        self.verticalSpacer = QSpacerItem(20, 86, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.horizontalLayout.addWidget(self.frame)


        self.retranslateUi(loginCard)

        QMetaObject.connectSlotsByName(loginCard)
    # setupUi

    def retranslateUi(self, loginCard):
        loginCard.setWindowTitle(QCoreApplication.translate("loginCard", u"Form", None))
        self.labelLogin.setText(QCoreApplication.translate("loginCard", u"Login", None))
        self.lineEditUser.setText("")
        self.lineEditUser.setPlaceholderText(QCoreApplication.translate("loginCard", u"Digite seu e-mail", None))
        self.lineEditPassword.setPlaceholderText(QCoreApplication.translate("loginCard", u"Digite sua senha", None))
        self.groupBox_8.setTitle("")
        self.btLogin.setText(QCoreApplication.translate("loginCard", u"LOGIN", None))
    # retranslateUi

