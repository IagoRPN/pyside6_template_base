# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'flags_manager_cardaMmZCu.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QAbstractScrollArea, QApplication, QComboBox, QFrame,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_flagsManagerCard(object):
    def setupUi(self, flagsManagerCard):
        if not flagsManagerCard.objectName():
            flagsManagerCard.setObjectName(u"flagsManagerCard")
        flagsManagerCard.resize(900, 600)
        flagsManagerCard.setMinimumSize(QSize(0, 0))
        self.horizontalLayout = QHBoxLayout(flagsManagerCard)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(flagsManagerCard)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(20, 20, 20, 20)
        self.horizontalGroupBox = QGroupBox(self.frame)
        self.horizontalGroupBox.setObjectName(u"horizontalGroupBox")
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalGroupBox)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_3)

        self.labelOrgID = QLabel(self.horizontalGroupBox)
        self.labelOrgID.setObjectName(u"labelOrgID")
        self.labelOrgID.setMaximumSize(QSize(60, 50))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelOrgID.setFont(font)

        self.horizontalLayout_2.addWidget(self.labelOrgID)

        self.lineEditOrgID = QLineEdit(self.horizontalGroupBox)
        self.lineEditOrgID.setObjectName(u"lineEditOrgID")
        self.lineEditOrgID.setMaximumSize(QSize(60, 30))
        self.lineEditOrgID.setMaxLength(10)
        self.lineEditOrgID.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lineEditOrgID)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_4)


        self.verticalLayout.addWidget(self.horizontalGroupBox)

        self.lineEditDeviceIdFlags = QLineEdit(self.frame)
        self.lineEditDeviceIdFlags.setObjectName(u"lineEditDeviceIdFlags")
        self.lineEditDeviceIdFlags.setMinimumSize(QSize(0, 50))
        self.lineEditDeviceIdFlags.setFont(font)
        self.lineEditDeviceIdFlags.setMaxLength(12)
        self.lineEditDeviceIdFlags.setEchoMode(QLineEdit.EchoMode.Normal)
        self.lineEditDeviceIdFlags.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.lineEditDeviceIdFlags)

        self.labelDeviceIdFlags = QLabel(self.frame)
        self.labelDeviceIdFlags.setObjectName(u"labelDeviceIdFlags")
        self.labelDeviceIdFlags.setMinimumSize(QSize(200, 50))
        self.labelDeviceIdFlags.setMaximumSize(QSize(300, 75))
        self.labelDeviceIdFlags.setFont(font)
        self.labelDeviceIdFlags.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.labelDeviceIdFlags, 0, Qt.AlignmentFlag.AlignHCenter)

        self.tableFlags = QTableWidget(self.frame)
        if (self.tableFlags.columnCount() < 6):
            self.tableFlags.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableFlags.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableFlags.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableFlags.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableFlags.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableFlags.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableFlags.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableFlags.setObjectName(u"tableFlags")
        self.tableFlags.setMaximumSize(QSize(16777215, 300))
        self.tableFlags.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.tableFlags.setSizeAdjustPolicy(QAbstractScrollArea.SizeAdjustPolicy.AdjustToContentsOnFirstShow)

        self.verticalLayout.addWidget(self.tableFlags)

        self.groupBox_5 = QGroupBox(self.frame)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.horizontalLayout_9 = QHBoxLayout(self.groupBox_5)
        self.horizontalLayout_9.setSpacing(10)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer)

        self.labelResetFlag = QLabel(self.groupBox_5)
        self.labelResetFlag.setObjectName(u"labelResetFlag")
        self.labelResetFlag.setMinimumSize(QSize(120, 10))
        self.labelResetFlag.setMaximumSize(QSize(120, 30))
        self.labelResetFlag.setFont(font)

        self.horizontalLayout_9.addWidget(self.labelResetFlag)

        self.comboBoxFlags = QComboBox(self.groupBox_5)
        self.comboBoxFlags.setObjectName(u"comboBoxFlags")
        self.comboBoxFlags.setMinimumSize(QSize(150, 10))
        self.comboBoxFlags.setMaximumSize(QSize(150, 30))

        self.horizontalLayout_9.addWidget(self.comboBoxFlags)

        self.btResetFlag = QPushButton(self.groupBox_5)
        self.btResetFlag.setObjectName(u"btResetFlag")
        self.btResetFlag.setMinimumSize(QSize(100, 10))
        self.btResetFlag.setMaximumSize(QSize(100, 30))

        self.horizontalLayout_9.addWidget(self.btResetFlag)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addWidget(self.groupBox_5)


        self.horizontalLayout.addWidget(self.frame)

        self.verticalSpacer = QSpacerItem(0, 597, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.horizontalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(flagsManagerCard)

        QMetaObject.connectSlotsByName(flagsManagerCard)
    # setupUi

    def retranslateUi(self, flagsManagerCard):
        flagsManagerCard.setWindowTitle(QCoreApplication.translate("flagsManagerCard", u"Form", None))
        self.labelOrgID.setText(QCoreApplication.translate("flagsManagerCard", u"OrgID:", None))
        self.labelDeviceIdFlags.setText(QCoreApplication.translate("flagsManagerCard", u"DEVICE ID", None))
        ___qtablewidgetitem = self.tableFlags.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("flagsManagerCard", u"flag", None));
        ___qtablewidgetitem1 = self.tableFlags.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("flagsManagerCard", u"status", None));
        ___qtablewidgetitem2 = self.tableFlags.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("flagsManagerCard", u"created at", None));
        ___qtablewidgetitem3 = self.tableFlags.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("flagsManagerCard", u"updated at", None));
        ___qtablewidgetitem4 = self.tableFlags.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("flagsManagerCard", u"created by", None));
        ___qtablewidgetitem5 = self.tableFlags.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("flagsManagerCard", u"update by", None));
        self.groupBox_5.setTitle("")
        self.labelResetFlag.setText(QCoreApplication.translate("flagsManagerCard", u"Reset Flag :", None))
        self.btResetFlag.setText(QCoreApplication.translate("flagsManagerCard", u"Reset", None))
    # retranslateUi

