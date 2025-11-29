# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jig_info_cardHRTEwU.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QWidget)
import resources_rc

class Ui_jigInfoCard(object):
    def setupUi(self, jigInfoCard):
        if not jigInfoCard.objectName():
            jigInfoCard.setObjectName(u"jigInfoCard")
        jigInfoCard.resize(583, 68)
        jigInfoCard.setMaximumSize(QSize(16777215, 146))
        self.horizontalLayout = QHBoxLayout(jigInfoCard)
        self.horizontalLayout.setSpacing(5)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.labelInfoJiga = QLabel(jigInfoCard)
        self.labelInfoJiga.setObjectName(u"labelInfoJiga")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.labelInfoJiga.setFont(font)

        self.horizontalLayout.addWidget(self.labelInfoJiga)

        self.labelSegger = QLabel(jigInfoCard)
        self.labelSegger.setObjectName(u"labelSegger")
        self.labelSegger.setMinimumSize(QSize(100, 0))
        self.labelSegger.setMaximumSize(QSize(100, 16777215))
        self.labelSegger.setFont(font)
        self.labelSegger.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout.addWidget(self.labelSegger)

        self.comboBoxSegger = QComboBox(jigInfoCard)
        self.comboBoxSegger.setObjectName(u"comboBoxSegger")
        self.comboBoxSegger.setMinimumSize(QSize(300, 50))
        self.comboBoxSegger.setMaximumSize(QSize(300, 50))
        self.comboBoxSegger.setFont(font)

        self.horizontalLayout.addWidget(self.comboBoxSegger)

        self.btStartJig = QPushButton(jigInfoCard)
        self.btStartJig.setObjectName(u"btStartJig")
        self.btStartJig.setMinimumSize(QSize(50, 50))
        self.btStartJig.setMaximumSize(QSize(50, 50))
        self.btStartJig.setFont(font)

        self.horizontalLayout.addWidget(self.btStartJig)


        self.retranslateUi(jigInfoCard)

        QMetaObject.connectSlotsByName(jigInfoCard)
    # setupUi

    def retranslateUi(self, jigInfoCard):
        jigInfoCard.setWindowTitle(QCoreApplication.translate("jigInfoCard", u"Form", None))
        self.labelInfoJiga.setText(QCoreApplication.translate("jigInfoCard", u"Jiga:", None))
        self.labelSegger.setText(QCoreApplication.translate("jigInfoCard", u"Segger:", None))
        self.btStartJig.setText(QCoreApplication.translate("jigInfoCard", u"T", None))
    # retranslateUi

