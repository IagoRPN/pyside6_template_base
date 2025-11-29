# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'test_result_cardlPulHd.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QSizePolicy, QVBoxLayout,
    QWidget)

from pyqtgraph import PlotWidget

class Ui_testResultCard(object):
    def setupUi(self, testResultCard):
        if not testResultCard.objectName():
            testResultCard.setObjectName(u"testResultCard")
        testResultCard.resize(806, 602)
        self.verticalLayout = QVBoxLayout(testResultCard)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_input = QFrame(testResultCard)
        self.frame_input.setObjectName(u"frame_input")
        self.frame_input.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_input.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_input)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.lineEditInput = QLineEdit(self.frame_input)
        self.lineEditInput.setObjectName(u"lineEditInput")
        self.lineEditInput.setMinimumSize(QSize(0, 60))
        self.lineEditInput.setMaximumSize(QSize(16777215, 60))
        font = QFont()
        font.setPointSize(30)
        font.setBold(True)
        self.lineEditInput.setFont(font)
        self.lineEditInput.setAutoFillBackground(True)
        self.lineEditInput.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_2.addWidget(self.lineEditInput)


        self.verticalLayout.addWidget(self.frame_input)

        self.frame_top = QFrame(testResultCard)
        self.frame_top.setObjectName(u"frame_top")
        self.frame_top.setAutoFillBackground(True)
        self.frame_top.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_top.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_top)
        self.horizontalLayout.setSpacing(5)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_result = QFrame(self.frame_top)
        self.frame_result.setObjectName(u"frame_result")
        self.frame_result.setMinimumSize(QSize(0, 70))
        self.frame_result.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_result.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_result)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_result = QLabel(self.frame_result)
        self.label_result.setObjectName(u"label_result")
        font1 = QFont()
        font1.setPointSize(12)
        font1.setBold(True)
        self.label_result.setFont(font1)
        self.label_result.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_4.addWidget(self.label_result)


        self.horizontalLayout.addWidget(self.frame_result)

        self.frame_status = QFrame(self.frame_top)
        self.frame_status.setObjectName(u"frame_status")
        self.frame_status.setMinimumSize(QSize(0, 70))
        self.frame_status.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_status.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_status)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_status = QLabel(self.frame_status)
        self.label_status.setObjectName(u"label_status")
        self.label_status.setFont(font1)
        self.label_status.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_5.addWidget(self.label_status)


        self.horizontalLayout.addWidget(self.frame_status)


        self.verticalLayout.addWidget(self.frame_top)

        self.framePulsesGraphic = QFrame(testResultCard)
        self.framePulsesGraphic.setObjectName(u"framePulsesGraphic")
        self.framePulsesGraphic.setFrameShape(QFrame.Shape.StyledPanel)
        self.framePulsesGraphic.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.framePulsesGraphic)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.graphicsViewPulseDebug = PlotWidget(self.framePulsesGraphic)
        self.graphicsViewPulseDebug.setObjectName(u"graphicsViewPulseDebug")
        self.graphicsViewPulseDebug.setMinimumSize(QSize(0, 100))
        self.graphicsViewPulseDebug.setAutoFillBackground(True)

        self.verticalLayout_11.addWidget(self.graphicsViewPulseDebug)

        self.groupBoxLabelPulses = QGroupBox(self.framePulsesGraphic)
        self.groupBoxLabelPulses.setObjectName(u"groupBoxLabelPulses")
        self.groupBoxLabelPulses.setMinimumSize(QSize(0, 60))
        self.groupBoxLabelPulses.setStyleSheet(u"QGroupBox {\n"
"        border: none;\n"
"    }")
        self.horizontalLayout_8 = QHBoxLayout(self.groupBoxLabelPulses)
        self.horizontalLayout_8.setSpacing(10)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 10, 0, 10)
        self.lblCh1 = QLabel(self.groupBoxLabelPulses)
        self.lblCh1.setObjectName(u"lblCh1")
        self.lblCh1.setMaximumSize(QSize(16777215, 40))
        font2 = QFont()
        font2.setPointSize(10)
        font2.setBold(True)
        self.lblCh1.setFont(font2)
        self.lblCh1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lblCh1)

        self.lblCh1Min = QLabel(self.groupBoxLabelPulses)
        self.lblCh1Min.setObjectName(u"lblCh1Min")
        self.lblCh1Min.setMaximumSize(QSize(16777215, 40))
        self.lblCh1Min.setFont(font2)
        self.lblCh1Min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lblCh1Min)

        self.lblCh1Max = QLabel(self.groupBoxLabelPulses)
        self.lblCh1Max.setObjectName(u"lblCh1Max")
        self.lblCh1Max.setMaximumSize(QSize(16777215, 40))
        self.lblCh1Max.setFont(font2)
        self.lblCh1Max.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lblCh1Max)

        self.lblCh2 = QLabel(self.groupBoxLabelPulses)
        self.lblCh2.setObjectName(u"lblCh2")
        self.lblCh2.setMaximumSize(QSize(16777215, 40))
        self.lblCh2.setFont(font2)
        self.lblCh2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lblCh2)

        self.lblCh2Min = QLabel(self.groupBoxLabelPulses)
        self.lblCh2Min.setObjectName(u"lblCh2Min")
        self.lblCh2Min.setMaximumSize(QSize(16777215, 40))
        self.lblCh2Min.setFont(font2)
        self.lblCh2Min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lblCh2Min)

        self.lblCh2Max = QLabel(self.groupBoxLabelPulses)
        self.lblCh2Max.setObjectName(u"lblCh2Max")
        self.lblCh2Max.setMaximumSize(QSize(16777215, 40))
        self.lblCh2Max.setFont(font2)
        self.lblCh2Max.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lblCh2Max)


        self.verticalLayout_11.addWidget(self.groupBoxLabelPulses)


        self.verticalLayout.addWidget(self.framePulsesGraphic)


        self.retranslateUi(testResultCard)

        QMetaObject.connectSlotsByName(testResultCard)
    # setupUi

    def retranslateUi(self, testResultCard):
        testResultCard.setWindowTitle(QCoreApplication.translate("testResultCard", u"Form", None))
        self.label_result.setText(QCoreApplication.translate("testResultCard", u"RESULT", None))
        self.label_status.setText(QCoreApplication.translate("testResultCard", u"STATUS", None))
        self.groupBoxLabelPulses.setTitle("")
        self.lblCh1.setText(QCoreApplication.translate("testResultCard", u"CH1", None))
        self.lblCh1Min.setText(QCoreApplication.translate("testResultCard", u"MIN", None))
        self.lblCh1Max.setText(QCoreApplication.translate("testResultCard", u"MAX", None))
        self.lblCh2.setText(QCoreApplication.translate("testResultCard", u"CH2", None))
        self.lblCh2Min.setText(QCoreApplication.translate("testResultCard", u"MIN", None))
        self.lblCh2Max.setText(QCoreApplication.translate("testResultCard", u"MAX", None))
    # retranslateUi

