# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QStackedWidget,
    QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout,
    QWidget)
import rc_images

class Ui_Widget(object):
    def setupUi(self, Widget):
        if not Widget.objectName():
            Widget.setObjectName(u"Widget")
        Widget.resize(1819, 1080)
        Widget.setMinimumSize(QSize(700, 700))
        font = QFont()
        font.setPointSize(23)
        Widget.setFont(font)
        Widget.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.491, y1:1, x2:0.503, y2:0, stop:0 rgba(14, 41, 72, 255), stop:1 rgba(0, 27, 154, 255));\n"
"background-color: rgb(16, 54, 72);")
        self.verticalLayout_7 = QVBoxLayout(Widget)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.Main_head = QFrame(Widget)
        self.Main_head.setObjectName(u"Main_head")
        self.Main_head.setMaximumSize(QSize(16777215, 150))
        self.Main_head.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.Main_head.setFrameShape(QFrame.Shape.StyledPanel)
        self.Main_head.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.Main_head)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.Main_head)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(200, 0))
        self.frame.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        font1 = QFont()
        font1.setFamilies([u"DejaVu Sans Book"])
        font1.setPointSize(80)
        font1.setBold(False)
        font1.setItalic(True)
        font1.setKerning(True)
        self.label_3.setFont(font1)
        self.label_3.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"font: italic 80pt \"DejaVu Sans Book\";")

        self.horizontalLayout_5.addWidget(self.label_3)


        self.horizontalLayout_3.addWidget(self.frame)

        self.label_56 = QFrame(self.Main_head)
        self.label_56.setObjectName(u"label_56")
        self.label_56.setMaximumSize(QSize(600, 16777215))
        self.label_56.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.label_56.setFrameShape(QFrame.Shape.StyledPanel)
        self.label_56.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.label_56)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_doctor = QLabel(self.label_56)
        self.label_doctor.setObjectName(u"label_doctor")
        font2 = QFont()
        font2.setPointSize(25)
        self.label_doctor.setFont(font2)
        self.label_doctor.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.label_doctor.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_4.addWidget(self.label_doctor)


        self.horizontalLayout_3.addWidget(self.label_56)


        self.verticalLayout_7.addWidget(self.Main_head)

        self.Main_body = QFrame(Widget)
        self.Main_body.setObjectName(u"Main_body")
        self.Main_body.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.Main_body.setFrameShape(QFrame.Shape.StyledPanel)
        self.Main_body.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.Main_body)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.Left_menu = QFrame(self.Main_body)
        self.Left_menu.setObjectName(u"Left_menu")
        self.Left_menu.setMinimumSize(QSize(100, 0))
        self.Left_menu.setMaximumSize(QSize(150, 16777215))
        self.Left_menu.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.Left_menu.setFrameShape(QFrame.Shape.StyledPanel)
        self.Left_menu.setFrameShadow(QFrame.Shadow.Raised)
        self.Left_menu.setLineWidth(19)

        self.horizontalLayout_2.addWidget(self.Left_menu)

        self.Central = QFrame(self.Main_body)
        self.Central.setObjectName(u"Central")
        self.Central.setStyleSheet(u"")
        self.Central.setFrameShape(QFrame.Shape.StyledPanel)
        self.Central.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_14 = QVBoxLayout(self.Central)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.stackedWidget = QStackedWidget(self.Central)
        self.stackedWidget.setObjectName(u"stackedWidget")
        font3 = QFont()
        font3.setStrikeOut(False)
        font3.setKerning(True)
        self.stackedWidget.setFont(font3)
        self.stackedWidget.setToolTipDuration(-1)
        self.stackedWidget.setStyleSheet(u"")
        self._1_login = QWidget()
        self._1_login.setObjectName(u"_1_login")
        font4 = QFont()
        font4.setPointSize(11)
        self._1_login.setFont(font4)
        self._1_login.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.verticalLayout_2 = QVBoxLayout(self._1_login)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self._1_login)
        self.label.setObjectName(u"label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setMaximumSize(QSize(16777215, 100))
        font5 = QFont()
        font5.setFamilies([u"DejaVu Sans"])
        font5.setPointSize(75)
        font5.setBold(False)
        font5.setItalic(False)
        self.label.setFont(font5)
        self.label.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_2.addWidget(self.label, 0, Qt.AlignmentFlag.AlignHCenter)

        self.box_doc = QComboBox(self._1_login)
        self.box_doc.addItem("")
        self.box_doc.addItem("")
        self.box_doc.addItem("")
        self.box_doc.addItem("")
        self.box_doc.setObjectName(u"box_doc")
        self.box_doc.setMinimumSize(QSize(700, 70))
        self.box_doc.setMaximumSize(QSize(700, 70))
        self.box_doc.setBaseSize(QSize(0, 0))
        font6 = QFont()
        font6.setFamilies([u"DejaVu Sans"])
        font6.setPointSize(35)
        self.box_doc.setFont(font6)
        self.box_doc.setToolTipDuration(-1)
        self.box_doc.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.box_doc.setAutoFillBackground(False)
        self.box_doc.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.box_doc.setEditable(False)
        self.box_doc.setMaxVisibleItems(10)
        self.box_doc.setInsertPolicy(QComboBox.InsertPolicy.InsertAtBottom)
        self.box_doc.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContentsOnFirstShow)
        self.box_doc.setMinimumContentsLength(0)
        self.box_doc.setIconSize(QSize(1, 1))
        self.box_doc.setDuplicatesEnabled(False)
        self.box_doc.setModelColumn(0)

        self.verticalLayout_2.addWidget(self.box_doc, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_80 = QFrame(self._1_login)
        self.frame_80.setObjectName(u"frame_80")
        self.frame_80.setMaximumSize(QSize(16777215, 150))
        self.frame_80.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_80.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_54 = QVBoxLayout(self.frame_80)
        self.verticalLayout_54.setObjectName(u"verticalLayout_54")

        self.verticalLayout_2.addWidget(self.frame_80)

        self.pushButton_6 = QPushButton(self._1_login)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setMinimumSize(QSize(700, 70))
        self.pushButton_6.setMaximumSize(QSize(800, 70))
        self.pushButton_6.setFont(font6)
        self.pushButton_6.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.pushButton_6.setIconSize(QSize(13, 16))

        self.verticalLayout_2.addWidget(self.pushButton_6, 0, Qt.AlignmentFlag.AlignHCenter)

        self.stackedWidget.addWidget(self._1_login)
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.comboBox = QComboBox(self.page)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(20, 50, 251, 61))
        self.comboBox.setStyleSheet(u"QComboBox {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"	background-color: rgb(30, 70, 91);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"QComboBox:pressed {\n"
"    background: #e0e0e0;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	wi"
                        "dth: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"    height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    border: 1px;\n"
"    background: rgb(198, 70, 0);\n"
"}\n"
"\n"
"QComboBox QAbstractItemView::item:selected {\n"
"    background: rgb(26, 95, 180);\n"
"    color: white;\n"
"}\n"
"")
        self.checkBox_3 = QCheckBox(self.page)
        self.checkBox_3.setObjectName(u"checkBox_3")
        self.checkBox_3.setGeometry(QRect(1150, 760, 211, 81))
        self.checkBox_3.setStyleSheet(u"QCheckBox {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"    spacing: 5px;\n"
"	border-radius: 20px;\n"
"	border: 1.5px solid white;\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	border-image: url(:/src/images/Square.png);\n"
"    width: 40px;\n"
"    height: 40px;\n"
"	\n"
"}\n"
"\n"
"")
        self.checkBox = QCheckBox(self.page)
        self.checkBox.setObjectName(u"checkBox")
        self.checkBox.setGeometry(QRect(10, 780, 231, 71))
        self.checkBox.setStyleSheet(u"QCheckBox {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"    spacing: 30px;\n"
"	border-radius: 20px;\n"
"	border: 1.5px solid white;\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"    background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 72, 0, 255), stop:0.107872 rgba(255, 72, 0, 243), stop:0.260933 rgba(255, 72, 0, 226), stop:0.402332 rgba(255, 72, 0, 204), stop:0.727 rgba(255, 84, 16, 151), stop:1 rgba(255, 255, 255, 0));\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-"
                        "left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"QCheckBox::indicator:pressed {\n"
""
                        "    background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 72, 0, 255), stop:0.107872 rgba(255, 72, 0, 243), stop:0.260933 rgba(255, 72, 0, 226), stop:0.402332 rgba(255, 72, 0, 204), stop:0.727 rgba(255, 84, 16, 151), stop:1 rgba(255, 255, 255, 0));\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}")
        self.checkBox_19 = QCheckBox(self.page)
        self.checkBox_19.setObjectName(u"checkBox_19")
        self.checkBox_19.setGeometry(QRect(0, 710, 211, 61))
        self.checkBox_19.setStyleSheet(u"QCheckBox {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::"
                        "hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440\u0438 \u043d\u0430\u0432\u0435"
                        "\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"QCheckBox::indicator:pressed {\n"
"    background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 72, 0, 255), stop:0.107872 rgba(255, 72, 0, 243), stop:0.260933 rgba(255, 72, 0, 226), stop:0.402332 rgba(255, 72, 0, 204), stop:0.727 rgba(255, 84, 16, 151), stop:1 rgba(255, 255, 255, 0));\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:"
                        "0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.pushButton_14 = QPushButton(self.page)
        self.pushButton_14.setObjectName(u"pushButton_14")
        self.pushButton_14.setGeometry(QRect(1360, 680, 221, 51))
        self.pushButton_14.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")
        self.frame_201 = QFrame(self.page)
        self.frame_201.setObjectName(u"frame_201")
        self.frame_201.setGeometry(QRect(1319, 30, 251, 281))
        self.frame_201.setStyleSheet(u"QFrame {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"background-color:;\n"
"	background-color: rgb(19, 46, 60);\n"
"\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 50px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")
        self.frame_201.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_201.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_170 = QVBoxLayout(self.frame_201)
        self.verticalLayout_170.setObjectName(u"verticalLayout_170")
        self.frame_202 = QFrame(self.frame_201)
        self.frame_202.setObjectName(u"frame_202")
        self.frame_202.setMaximumSize(QSize(500, 80))
        self.frame_202.setFont(font4)
        self.frame_202.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")
        self.frame_202.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_202.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_171 = QVBoxLayout(self.frame_202)
        self.verticalLayout_171.setObjectName(u"verticalLayout_171")
        self.label_98 = QLabel(self.frame_202)
        self.label_98.setObjectName(u"label_98")
        font7 = QFont()
        font7.setPointSize(30)
        self.label_98.setFont(font7)
        self.label_98.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")

        self.verticalLayout_171.addWidget(self.label_98, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_170.addWidget(self.frame_202, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_203 = QFrame(self.frame_201)
        self.frame_203.setObjectName(u"frame_203")
        self.frame_203.setMaximumSize(QSize(16777215, 80))
        self.frame_203.setStyleSheet(u"	border-radius: 40px;\n"
"background-color: rgb(30, 70, 91);\n"
"")
        self.frame_203.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_203.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_54 = QHBoxLayout(self.frame_203)
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.label_99 = QLabel(self.frame_203)
        self.label_99.setObjectName(u"label_99")
        self.label_99.setMaximumSize(QSize(200, 16777215))
        font8 = QFont()
        font8.setPointSize(15)
        self.label_99.setFont(font8)
        self.label_99.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);\n"
"border-color: rgba(30, 70, 91, 0);")

        self.horizontalLayout_54.addWidget(self.label_99)

        self.label_100 = QLabel(self.frame_203)
        self.label_100.setObjectName(u"label_100")
        self.label_100.setMaximumSize(QSize(200, 16777215))
        self.label_100.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);\n"
"border-color: rgba(30, 70, 91, 0);")

        self.horizontalLayout_54.addWidget(self.label_100)


        self.verticalLayout_170.addWidget(self.frame_203)

        self.frame_204 = QFrame(self.frame_201)
        self.frame_204.setObjectName(u"frame_204")
        self.frame_204.setMaximumSize(QSize(16777215, 80))
        self.frame_204.setStyleSheet(u"background-color: rgb(30, 70, 91);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;")
        self.frame_204.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_204.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_77 = QHBoxLayout(self.frame_204)
        self.horizontalLayout_77.setObjectName(u"horizontalLayout_77")
        self.label_101 = QLabel(self.frame_204)
        self.label_101.setObjectName(u"label_101")
        self.label_101.setMaximumSize(QSize(200, 16777215))
        self.label_101.setFont(font8)
        self.label_101.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);\n"
"border-color: rgba(30, 70, 91, 0);")

        self.horizontalLayout_77.addWidget(self.label_101)

        self.label_102 = QLabel(self.frame_204)
        self.label_102.setObjectName(u"label_102")
        self.label_102.setMaximumSize(QSize(200, 16777215))
        self.label_102.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);\n"
"border-color: rgba(30, 70, 91, 0);")

        self.horizontalLayout_77.addWidget(self.label_102)


        self.verticalLayout_170.addWidget(self.frame_204)

        self.stackedWidget.addWidget(self.page)
        self._10_setting = QWidget()
        self._10_setting.setObjectName(u"_10_setting")
        self.horizontalLayout_22 = QHBoxLayout(self._10_setting)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.frame_59 = QFrame(self._10_setting)
        self.frame_59.setObjectName(u"frame_59")
        self.frame_59.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"")
        self.frame_59.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_59.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_93 = QVBoxLayout(self.frame_59)
        self.verticalLayout_93.setObjectName(u"verticalLayout_93")
        self.button_doc_notes = QPushButton(self.frame_59)
        self.button_doc_notes.setObjectName(u"button_doc_notes")
        self.button_doc_notes.setMinimumSize(QSize(800, 70))
        self.button_doc_notes.setMaximumSize(QSize(500, 16777215))
        font9 = QFont()
        font9.setFamilies([u"DejaVu Sans"])
        font9.setPointSize(22)
        self.button_doc_notes.setFont(font9)
        self.button_doc_notes.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_93.addWidget(self.button_doc_notes, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pushButton_42 = QPushButton(self.frame_59)
        self.pushButton_42.setObjectName(u"pushButton_42")
        self.pushButton_42.setMinimumSize(QSize(800, 70))
        self.pushButton_42.setMaximumSize(QSize(500, 16777215))
        self.pushButton_42.setFont(font9)
        self.pushButton_42.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_93.addWidget(self.pushButton_42, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pushButton_43 = QPushButton(self.frame_59)
        self.pushButton_43.setObjectName(u"pushButton_43")
        self.pushButton_43.setMinimumSize(QSize(800, 70))
        self.pushButton_43.setMaximumSize(QSize(500, 16777215))
        self.pushButton_43.setFont(font9)
        self.pushButton_43.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_93.addWidget(self.pushButton_43, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_22.addWidget(self.frame_59)

        self.frame_58 = QFrame(self._10_setting)
        self.frame_58.setObjectName(u"frame_58")
        self.frame_58.setMinimumSize(QSize(0, 0))
        self.frame_58.setMaximumSize(QSize(150, 16777215))
        self.frame_58.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_58.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_58.setFrameShadow(QFrame.Shadow.Raised)
        self.pushButton_45 = QPushButton(self.frame_58)
        self.pushButton_45.setObjectName(u"pushButton_45")
        self.pushButton_45.setGeometry(QRect(30, 440, 74, 47))
        self.pushButton_45.setMinimumSize(QSize(74, 47))
        self.pushButton_45.setMaximumSize(QSize(74, 47))
        self.pushButton_45.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"border-radius: 20px;\n"
"border: 1.5px solid black;")
        icon = QIcon()
        icon.addFile(u"src/images/england.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_45.setIcon(icon)
        self.pushButton_45.setIconSize(QSize(80, 80))
        self.pushButton_44 = QPushButton(self.frame_58)
        self.pushButton_44.setObjectName(u"pushButton_44")
        self.pushButton_44.setGeometry(QRect(30, 210, 74, 47))
        self.pushButton_44.setMinimumSize(QSize(74, 47))
        self.pushButton_44.setMaximumSize(QSize(74, 47))
        self.pushButton_44.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"\n"
"border: 1.5px solid black;")
        icon1 = QIcon()
        icon1.addFile(u"src/images/russia.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_44.setIcon(icon1)
        self.pushButton_44.setIconSize(QSize(80, 80))

        self.horizontalLayout_22.addWidget(self.frame_58)

        self.stackedWidget.addWidget(self._10_setting)
        self._11_admin = QWidget()
        self._11_admin.setObjectName(u"_11_admin")
        self.verticalLayout_95 = QVBoxLayout(self._11_admin)
        self.verticalLayout_95.setObjectName(u"verticalLayout_95")
        self.frame_60 = QFrame(self._11_admin)
        self.frame_60.setObjectName(u"frame_60")
        self.frame_60.setMaximumSize(QSize(16777215, 80))
        self.frame_60.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_60.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_60.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_96 = QVBoxLayout(self.frame_60)
        self.verticalLayout_96.setObjectName(u"verticalLayout_96")
        self.label_51 = QLabel(self.frame_60)
        self.label_51.setObjectName(u"label_51")
        self.label_51.setFont(font9)
        self.label_51.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_96.addWidget(self.label_51, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_95.addWidget(self.frame_60)

        self.frame_111 = QFrame(self._11_admin)
        self.frame_111.setObjectName(u"frame_111")
        self.frame_111.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_111.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_111.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_97 = QVBoxLayout(self.frame_111)
        self.verticalLayout_97.setObjectName(u"verticalLayout_97")
        self.frame_112 = QFrame(self.frame_111)
        self.frame_112.setObjectName(u"frame_112")
        self.frame_112.setMaximumSize(QSize(16777215, 150))
        self.frame_112.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_112.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_112.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_94 = QVBoxLayout(self.frame_112)
        self.verticalLayout_94.setObjectName(u"verticalLayout_94")
        self.label_55 = QLabel(self.frame_112)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setFont(font6)
        self.label_55.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_94.addWidget(self.label_55, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_97.addWidget(self.frame_112)

        self.frame_113 = QFrame(self.frame_111)
        self.frame_113.setObjectName(u"frame_113")
        self.frame_113.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"")
        self.frame_113.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_113.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_45 = QHBoxLayout(self.frame_113)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.frame_114 = QFrame(self.frame_113)
        self.frame_114.setObjectName(u"frame_114")
        self.frame_114.setMinimumSize(QSize(800, 0))
        self.frame_114.setMaximumSize(QSize(16777215, 16777215))
        self.frame_114.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"")
        self.frame_114.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_114.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_98 = QVBoxLayout(self.frame_114)
        self.verticalLayout_98.setObjectName(u"verticalLayout_98")
        self.tableWidget = QTableWidget(self.frame_114)
        if (self.tableWidget.columnCount() < 3):
            self.tableWidget.setColumnCount(3)
        font10 = QFont()
        font10.setPointSize(20)
        __qtablewidgetitem = QTableWidgetItem()
        __qtablewidgetitem.setFont(font10);
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        __qtablewidgetitem1.setFont(font10);
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        __qtablewidgetitem2.setFont(font10);
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget.setObjectName(u"tableWidget")
        font11 = QFont()
        font11.setFamilies([u"DejaVu Sans"])
        font11.setPointSize(17)
        font11.setWeight(QFont.Medium)
        self.tableWidget.setFont(font11)
        self.tableWidget.viewport().setProperty(u"cursor", QCursor(Qt.CursorShape.IBeamCursor))
        self.tableWidget.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"color: rgb(255, 255, 255);\n"
"\n"
"border: 1.5px solid white;\n"
"")
        self.tableWidget.setFrameShape(QFrame.Shape.StyledPanel)
        self.tableWidget.setFrameShadow(QFrame.Shadow.Plain)
        self.tableWidget.setLineWidth(0)
        self.tableWidget.setMidLineWidth(0)
        self.tableWidget.setAlternatingRowColors(False)
        self.tableWidget.setRowCount(0)
        self.tableWidget.setColumnCount(3)
        self.tableWidget.horizontalHeader().setVisible(True)
        self.tableWidget.horizontalHeader().setCascadingSectionResizes(True)
        self.tableWidget.horizontalHeader().setMinimumSectionSize(23)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(250)
        self.tableWidget.horizontalHeader().setHighlightSections(True)
        self.tableWidget.horizontalHeader().setProperty(u"showSortIndicator", True)
        self.tableWidget.horizontalHeader().setStretchLastSection(True)
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.verticalHeader().setCascadingSectionResizes(True)
        self.tableWidget.verticalHeader().setHighlightSections(False)

        self.verticalLayout_98.addWidget(self.tableWidget)


        self.horizontalLayout_45.addWidget(self.frame_114)

        self.frame_115 = QFrame(self.frame_113)
        self.frame_115.setObjectName(u"frame_115")
        self.frame_115.setMinimumSize(QSize(400, 0))
        self.frame_115.setMaximumSize(QSize(450, 16777215))
        self.frame_115.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"")
        self.frame_115.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_115.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_101 = QVBoxLayout(self.frame_115)
        self.verticalLayout_101.setObjectName(u"verticalLayout_101")
        self.frame_116 = QFrame(self.frame_115)
        self.frame_116.setObjectName(u"frame_116")
        self.frame_116.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_116.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_116.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_99 = QVBoxLayout(self.frame_116)
        self.verticalLayout_99.setObjectName(u"verticalLayout_99")
        self.label_52 = QLabel(self.frame_116)
        self.label_52.setObjectName(u"label_52")
        self.label_52.setMaximumSize(QSize(16777215, 50))
        font12 = QFont()
        font12.setFamilies([u"DejaVu Sans"])
        font12.setPointSize(20)
        self.label_52.setFont(font12)
        self.label_52.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_99.addWidget(self.label_52)

        self._Docname_Edit = QLineEdit(self.frame_116)
        self._Docname_Edit.setObjectName(u"_Docname_Edit")
        self._Docname_Edit.setMinimumSize(QSize(0, 70))
        self._Docname_Edit.setFont(font12)
        self._Docname_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"")

        self.verticalLayout_99.addWidget(self._Docname_Edit)

        self.label_53 = QLabel(self.frame_116)
        self.label_53.setObjectName(u"label_53")
        self.label_53.setFont(font12)
        self.label_53.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_99.addWidget(self.label_53)

        self._2Docname_Edit = QLineEdit(self.frame_116)
        self._2Docname_Edit.setObjectName(u"_2Docname_Edit")
        self._2Docname_Edit.setMinimumSize(QSize(0, 70))
        self._2Docname_Edit.setFont(font12)
        self._2Docname_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"")

        self.verticalLayout_99.addWidget(self._2Docname_Edit)

        self.label_54 = QLabel(self.frame_116)
        self.label_54.setObjectName(u"label_54")
        self.label_54.setFont(font12)
        self.label_54.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_99.addWidget(self.label_54)

        self._3Docname_Edit = QLineEdit(self.frame_116)
        self._3Docname_Edit.setObjectName(u"_3Docname_Edit")
        self._3Docname_Edit.setMinimumSize(QSize(0, 70))
        self._3Docname_Edit.setFont(font12)
        self._3Docname_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"")

        self.verticalLayout_99.addWidget(self._3Docname_Edit)


        self.verticalLayout_101.addWidget(self.frame_116, 0, Qt.AlignmentFlag.AlignTop)

        self.frame_117 = QFrame(self.frame_115)
        self.frame_117.setObjectName(u"frame_117")
        self.frame_117.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_117.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_117.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_100 = QVBoxLayout(self.frame_117)
        self.verticalLayout_100.setObjectName(u"verticalLayout_100")
        self.save_Doc_name = QPushButton(self.frame_117)
        self.save_Doc_name.setObjectName(u"save_Doc_name")
        self.save_Doc_name.setMinimumSize(QSize(0, 70))
        font13 = QFont()
        font13.setFamilies([u"DejaVu Sans"])
        font13.setPointSize(27)
        self.save_Doc_name.setFont(font13)
        self.save_Doc_name.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.885, y1:1, x2:0.375, y2:0, stop:0 rgba(29, 154, 0, 255), stop:1 rgba(0, 255, 38, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"")

        self.verticalLayout_100.addWidget(self.save_Doc_name)

        self.delete_button = QPushButton(self.frame_117)
        self.delete_button.setObjectName(u"delete_button")
        self.delete_button.setMinimumSize(QSize(0, 70))
        self.delete_button.setFont(font13)
        self.delete_button.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(255, 0, 142, 255), stop:1 rgba(143, 0, 0, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid white;\n"
"")

        self.verticalLayout_100.addWidget(self.delete_button)

        self.pushButton_22 = QPushButton(self.frame_117)
        self.pushButton_22.setObjectName(u"pushButton_22")
        self.pushButton_22.setMinimumSize(QSize(0, 70))
        self.pushButton_22.setFont(font13)
        self.pushButton_22.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid black;\n"
"border-color: 1.5px white;\n"
"")

        self.verticalLayout_100.addWidget(self.pushButton_22)


        self.verticalLayout_101.addWidget(self.frame_117)


        self.horizontalLayout_45.addWidget(self.frame_115)


        self.verticalLayout_97.addWidget(self.frame_113)


        self.verticalLayout_95.addWidget(self.frame_111)

        self.stackedWidget.addWidget(self._11_admin)
        self._2_pacient = QWidget()
        self._2_pacient.setObjectName(u"_2_pacient")
        self._2_pacient.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.verticalLayout_3 = QVBoxLayout(self._2_pacient)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.widget_2 = QWidget(self._2_pacient)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.verticalLayout_52 = QVBoxLayout(self.widget_2)
        self.verticalLayout_52.setSpacing(0)
        self.verticalLayout_52.setObjectName(u"verticalLayout_52")
        self.frame_56 = QFrame(self.widget_2)
        self.frame_56.setObjectName(u"frame_56")
        self.frame_56.setMinimumSize(QSize(1000, 220))
        self.frame_56.setMaximumSize(QSize(1000, 170))
        self.frame_56.setStyleSheet(u"")
        self.frame_56.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_56.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_53 = QVBoxLayout(self.frame_56)
        self.verticalLayout_53.setObjectName(u"verticalLayout_53")
        self.label_25 = QLabel(self.frame_56)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setFont(font5)
        self.label_25.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_53.addWidget(self.label_25, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_52.addWidget(self.frame_56, 0, Qt.AlignmentFlag.AlignHCenter)

        self.box_pacient = QComboBox(self.widget_2)
        self.box_pacient.addItem("")
        self.box_pacient.addItem("")
        self.box_pacient.addItem("")
        self.box_pacient.addItem("")
        self.box_pacient.setObjectName(u"box_pacient")
        self.box_pacient.setMinimumSize(QSize(700, 70))
        self.box_pacient.setMaximumSize(QSize(600, 70))
        self.box_pacient.setFont(font6)
        self.box_pacient.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_52.addWidget(self.box_pacient, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_57 = QFrame(self.widget_2)
        self.frame_57.setObjectName(u"frame_57")
        self.frame_57.setMinimumSize(QSize(0, 150))
        self.frame_57.setMaximumSize(QSize(16777215, 120))
        self.frame_57.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_57.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_52.addWidget(self.frame_57)

        self.frame_124 = QFrame(self.widget_2)
        self.frame_124.setObjectName(u"frame_124")
        self.frame_124.setMinimumSize(QSize(0, 350))
        self.frame_124.setMaximumSize(QSize(16777215, 250))
        self.frame_124.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_124.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_27 = QVBoxLayout(self.frame_124)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.frame_128 = QFrame(self.frame_124)
        self.frame_128.setObjectName(u"frame_128")
        self.frame_128.setMinimumSize(QSize(700, 0))
        self.frame_128.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_128.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_113 = QVBoxLayout(self.frame_128)
        self.verticalLayout_113.setObjectName(u"verticalLayout_113")
        self.pushButton_7 = QPushButton(self.frame_128)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setMinimumSize(QSize(700, 70))
        self.pushButton_7.setMaximumSize(QSize(700, 70))
        self.pushButton_7.setFont(font6)
        self.pushButton_7.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_113.addWidget(self.pushButton_7)


        self.verticalLayout_27.addWidget(self.frame_128)

        self.frame_129 = QFrame(self.frame_124)
        self.frame_129.setObjectName(u"frame_129")
        self.frame_129.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_129.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_118 = QVBoxLayout(self.frame_129)
        self.verticalLayout_118.setObjectName(u"verticalLayout_118")
        self.push_backButton_1 = QPushButton(self.frame_129)
        self.push_backButton_1.setObjectName(u"push_backButton_1")
        self.push_backButton_1.setMinimumSize(QSize(700, 70))
        self.push_backButton_1.setFont(font6)
        self.push_backButton_1.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	\n"
"	\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(29, 212, 194, 0), stop:0.768817 rgba(33, 154, 142, 151), stop:0.828725 rgba(33, 154, 142, 204), stop:0.8861 rgba(32, 154, 142, 226), stop:0.970149 rgba(33, 154, 142, 243), stop:1 rgba(33, 154, 142, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	backg"
                        "round-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_118.addWidget(self.push_backButton_1, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_27.addWidget(self.frame_129, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_52.addWidget(self.frame_124, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_3.addWidget(self.widget_2)

        self.widget_3 = QWidget(self._2_pacient)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMaximumSize(QSize(16777215, 100))
        self.widget_3.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.verticalLayout_5 = QVBoxLayout(self.widget_3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")

        self.verticalLayout_3.addWidget(self.widget_3)

        self.stackedWidget.addWidget(self._2_pacient)
        self._3_FIO = QWidget()
        self._3_FIO.setObjectName(u"_3_FIO")
        self.verticalLayout_57 = QVBoxLayout(self._3_FIO)
        self.verticalLayout_57.setObjectName(u"verticalLayout_57")
        self.frame_3 = QFrame(self._3_FIO)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_15 = QVBoxLayout(self.frame_3)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.frame_4 = QFrame(self.frame_3)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setMaximumSize(QSize(16777215, 80))
        self.frame_4.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_58 = QVBoxLayout(self.frame_4)
        self.verticalLayout_58.setObjectName(u"verticalLayout_58")
        self.label_9 = QLabel(self.frame_4)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(0, 0))
        font14 = QFont()
        font14.setFamilies([u"DejaVu Sans"])
        font14.setPointSize(50)
        self.label_9.setFont(font14)
        self.label_9.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_58.addWidget(self.label_9, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_15.addWidget(self.frame_4)

        self.frame_6 = QFrame(self.frame_3)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_40 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setSpacing(0)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.horizontalSpacer_7 = QSpacerItem(69, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_32.addItem(self.horizontalSpacer_7)

        self.frame_7 = QFrame(self.frame_6)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setMinimumSize(QSize(500, 0))
        self.frame_7.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.frame_7)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.frame_9 = QFrame(self.frame_7)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_9.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_25 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_31 = QLabel(self.frame_9)
        self.label_31.setObjectName(u"label_31")
        font15 = QFont()
        font15.setFamilies([u"DejaVu Sans"])
        font15.setPointSize(33)
        self.label_31.setFont(font15)
        self.label_31.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_25.addWidget(self.label_31, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_13.addWidget(self.frame_9)

        self.frame_10 = QFrame(self.frame_7)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_10.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_26 = QHBoxLayout(self.frame_10)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.label_32 = QLabel(self.frame_10)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setFont(font15)
        self.label_32.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_26.addWidget(self.label_32, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_13.addWidget(self.frame_10)

        self.frame_61 = QFrame(self.frame_7)
        self.frame_61.setObjectName(u"frame_61")
        self.frame_61.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_61.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_61.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_27 = QHBoxLayout(self.frame_61)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.label_33 = QLabel(self.frame_61)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setFont(font15)
        self.label_33.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_27.addWidget(self.label_33, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_13.addWidget(self.frame_61)

        self.frame_62 = QFrame(self.frame_7)
        self.frame_62.setObjectName(u"frame_62")
        self.frame_62.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_62.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_62.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_28 = QHBoxLayout(self.frame_62)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.label_34 = QLabel(self.frame_62)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setFont(font15)
        self.label_34.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_28.addWidget(self.label_34, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_13.addWidget(self.frame_62)

        self.frame_63 = QFrame(self.frame_7)
        self.frame_63.setObjectName(u"frame_63")
        self.frame_63.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_63.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_63.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_29 = QHBoxLayout(self.frame_63)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.label_35 = QLabel(self.frame_63)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setFont(font15)
        self.label_35.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_29.addWidget(self.label_35, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_13.addWidget(self.frame_63)

        self.frame_64 = QFrame(self.frame_7)
        self.frame_64.setObjectName(u"frame_64")
        self.frame_64.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_64.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_64.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_31 = QHBoxLayout(self.frame_64)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.label_36 = QLabel(self.frame_64)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setFont(font15)
        self.label_36.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_31.addWidget(self.label_36, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_13.addWidget(self.frame_64)


        self.horizontalLayout_32.addWidget(self.frame_7)


        self.horizontalLayout_40.addLayout(self.horizontalLayout_32)

        self.horizontalSpacer_11 = QSpacerItem(32, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_40.addItem(self.horizontalSpacer_11)

        self.frame_8 = QFrame(self.frame_6)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_8.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.frame_8)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.horizontalLayout_34 = QHBoxLayout()
        self.horizontalLayout_34.setSpacing(0)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.frame_65 = QFrame(self.frame_8)
        self.frame_65.setObjectName(u"frame_65")
        self.frame_65.setMinimumSize(QSize(350, 0))
        self.frame_65.setMaximumSize(QSize(500, 16777215))
        self.frame_65.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_65.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_65.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_65)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self._name_Edit = QLineEdit(self.frame_65)
        self._name_Edit.setObjectName(u"_name_Edit")
        self._name_Edit.setMinimumSize(QSize(200, 70))
        self._name_Edit.setMaximumSize(QSize(16777215, 50))
        self._name_Edit.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(94, 110, 255, 255), stop:1 rgba(0, 7, 120, 255));\n"
"border-radius: 20px;\n"
"border: 1.5px solid black;\n"
"border-color: 1.5px white;\n"
"\n"
"\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;")

        self.horizontalLayout_6.addWidget(self._name_Edit)


        self.horizontalLayout_34.addWidget(self.frame_65)

        self.horizontalSpacer = QSpacerItem(198, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_34.addItem(self.horizontalSpacer)


        self.verticalLayout_12.addLayout(self.horizontalLayout_34)

        self.horizontalLayout_35 = QHBoxLayout()
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.frame_66 = QFrame(self.frame_8)
        self.frame_66.setObjectName(u"frame_66")
        self.frame_66.setMinimumSize(QSize(350, 0))
        self.frame_66.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_66.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_66.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_66)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self._2name_Edit = QLineEdit(self.frame_66)
        self._2name_Edit.setObjectName(u"_2name_Edit")
        self._2name_Edit.setMinimumSize(QSize(0, 70))
        self._2name_Edit.setMaximumSize(QSize(16777215, 50))
        self._2name_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 3px solid black;\n"
"border-color: 3px white;")

        self.horizontalLayout_7.addWidget(self._2name_Edit)


        self.horizontalLayout_35.addWidget(self.frame_66)

        self.horizontalSpacer_2 = QSpacerItem(178, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_35.addItem(self.horizontalSpacer_2)


        self.verticalLayout_12.addLayout(self.horizontalLayout_35)

        self.horizontalLayout_36 = QHBoxLayout()
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.frame_67 = QFrame(self.frame_8)
        self.frame_67.setObjectName(u"frame_67")
        self.frame_67.setMinimumSize(QSize(350, 0))
        self.frame_67.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_67.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_67.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_67)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self._3name_Edit = QLineEdit(self.frame_67)
        self._3name_Edit.setObjectName(u"_3name_Edit")
        self._3name_Edit.setMinimumSize(QSize(0, 70))
        self._3name_Edit.setMaximumSize(QSize(16777215, 50))
        self._3name_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 3px solid black;\n"
"border-color: 3px white;")

        self.horizontalLayout_8.addWidget(self._3name_Edit)


        self.horizontalLayout_36.addWidget(self.frame_67)

        self.horizontalSpacer_3 = QSpacerItem(168, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_36.addItem(self.horizontalSpacer_3)


        self.verticalLayout_12.addLayout(self.horizontalLayout_36)

        self.horizontalLayout_37 = QHBoxLayout()
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.frame_68 = QFrame(self.frame_8)
        self.frame_68.setObjectName(u"frame_68")
        self.frame_68.setMinimumSize(QSize(350, 0))
        self.frame_68.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_68.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_68.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_68)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.age_Edit = QLineEdit(self.frame_68)
        self.age_Edit.setObjectName(u"age_Edit")
        self.age_Edit.setMinimumSize(QSize(0, 70))
        self.age_Edit.setMaximumSize(QSize(16777215, 50))
        self.age_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 3px solid black;\n"
"border-color: 3px white;")

        self.horizontalLayout_9.addWidget(self.age_Edit)


        self.horizontalLayout_37.addWidget(self.frame_68)

        self.horizontalSpacer_4 = QSpacerItem(148, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_37.addItem(self.horizontalSpacer_4)


        self.verticalLayout_12.addLayout(self.horizontalLayout_37)

        self.horizontalLayout_38 = QHBoxLayout()
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.frame_69 = QFrame(self.frame_8)
        self.frame_69.setObjectName(u"frame_69")
        self.frame_69.setMinimumSize(QSize(346, 0))
        self.frame_69.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_69.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_69.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_23 = QHBoxLayout(self.frame_69)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.sex_Box = QComboBox(self.frame_69)
        self.sex_Box.addItem("")
        self.sex_Box.addItem("")
        self.sex_Box.setObjectName(u"sex_Box")
        self.sex_Box.setMinimumSize(QSize(338, 70))
        self.sex_Box.setFont(font10)
        self.sex_Box.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     height: 30px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.sex_Box.setEditable(False)

        self.horizontalLayout_23.addWidget(self.sex_Box)


        self.horizontalLayout_38.addWidget(self.frame_69)

        self.horizontalSpacer_5 = QSpacerItem(158, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_38.addItem(self.horizontalSpacer_5)


        self.verticalLayout_12.addLayout(self.horizontalLayout_38)

        self.horizontalLayout_39 = QHBoxLayout()
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.frame_70 = QFrame(self.frame_8)
        self.frame_70.setObjectName(u"frame_70")
        self.frame_70.setMinimumSize(QSize(350, 0))
        self.frame_70.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_70.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_70.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_24 = QHBoxLayout(self.frame_70)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.ID_Edit = QLineEdit(self.frame_70)
        self.ID_Edit.setObjectName(u"ID_Edit")
        self.ID_Edit.setMinimumSize(QSize(0, 70))
        self.ID_Edit.setMaximumSize(QSize(16777215, 50))
        self.ID_Edit.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 3px solid black;\n"
"border-color: 3px white;")

        self.horizontalLayout_24.addWidget(self.ID_Edit)


        self.horizontalLayout_39.addWidget(self.frame_70)

        self.horizontalSpacer_6 = QSpacerItem(148, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_39.addItem(self.horizontalSpacer_6)


        self.verticalLayout_12.addLayout(self.horizontalLayout_39)


        self.horizontalLayout_40.addWidget(self.frame_8)


        self.verticalLayout_15.addWidget(self.frame_6)

        self.frame_5 = QFrame(self.frame_3)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMaximumSize(QSize(16777215, 80))
        self.frame_5.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_33 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.push_backButton_2 = QPushButton(self.frame_5)
        self.push_backButton_2.setObjectName(u"push_backButton_2")
        self.push_backButton_2.setMinimumSize(QSize(300, 70))
        font16 = QFont()
        font16.setFamilies([u"DejaVu Sans"])
        font16.setPointSize(25)
        self.push_backButton_2.setFont(font16)
        self.push_backButton_2.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_33.addWidget(self.push_backButton_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.horizontalSpacer_12 = QSpacerItem(70, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_33.addItem(self.horizontalSpacer_12)

        self.Button_save_pacient = QPushButton(self.frame_5)
        self.Button_save_pacient.setObjectName(u"Button_save_pacient")
        self.Button_save_pacient.setMinimumSize(QSize(300, 70))
        self.Button_save_pacient.setMaximumSize(QSize(500, 70))
        self.Button_save_pacient.setFont(font16)
        self.Button_save_pacient.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_33.addWidget(self.Button_save_pacient, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_15.addWidget(self.frame_5, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_57.addWidget(self.frame_3)

        self.stackedWidget.addWidget(self._3_FIO)
        self._3_1anamnez = QWidget()
        self._3_1anamnez.setObjectName(u"_3_1anamnez")
        self.verticalLayout_120 = QVBoxLayout(self._3_1anamnez)
        self.verticalLayout_120.setObjectName(u"verticalLayout_120")
        self.frame_13 = QFrame(self._3_1anamnez)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setMinimumSize(QSize(0, 0))
        self.frame_13.setMaximumSize(QSize(16777215, 100))
        self.frame_13.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_121 = QVBoxLayout(self.frame_13)
        self.verticalLayout_121.setObjectName(u"verticalLayout_121")
        self.label_57 = QLabel(self.frame_13)
        self.label_57.setObjectName(u"label_57")
        font17 = QFont()
        font17.setPointSize(50)
        self.label_57.setFont(font17)

        self.verticalLayout_121.addWidget(self.label_57, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_120.addWidget(self.frame_13)

        self.frame_131 = QFrame(self._3_1anamnez)
        self.frame_131.setObjectName(u"frame_131")
        self.frame_131.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_131.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.frame_131)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.frame_133 = QFrame(self.frame_131)
        self.frame_133.setObjectName(u"frame_133")
        self.frame_133.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_133.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_133.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_122 = QVBoxLayout(self.frame_133)
        self.verticalLayout_122.setObjectName(u"verticalLayout_122")
        self.checkBox_4 = QCheckBox(self.frame_133)
        self.checkBox_4.setObjectName(u"checkBox_4")
        self.checkBox_4.setMinimumSize(QSize(500, 100))
        self.checkBox_4.setMaximumSize(QSize(550, 16777215))
        font18 = QFont()
        font18.setPointSize(18)
        font18.setBold(False)
        font18.setItalic(False)
        font18.setUnderline(False)
        font18.setStrikeOut(False)
        font18.setKerning(True)
        font18.setStyleStrategy(QFont.PreferDefault)
        font18.setHintingPreference(QFont.PreferDefaultHinting)
        self.checkBox_4.setFont(font18)
        self.checkBox_4.setMouseTracking(True)
        self.checkBox_4.setTabletTracking(False)
        self.checkBox_4.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.checkBox_4.setAcceptDrops(False)
        self.checkBox_4.setAutoFillBackground(False)
        self.checkBox_4.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.checkBox_4.setText(u"\u0427\u0430\u0441\u0442\u043e\u0435 \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u043d\u0438\u0435 \u0441\u043e\u043b\u044f\u0440\u0438\u044f\n"
" (\u0440\u0435\u043a\u0440\u0435\u0430\u0446\u0438\u043e\u043d\u043d\u043e)")

        self.verticalLayout_122.addWidget(self.checkBox_4)

        self.checkBox_5 = QCheckBox(self.frame_133)
        self.checkBox_5.setObjectName(u"checkBox_5")
        self.checkBox_5.setMinimumSize(QSize(500, 100))
        self.checkBox_5.setMaximumSize(QSize(600, 16777215))
        font19 = QFont()
        font19.setPointSize(18)
        self.checkBox_5.setFont(font19)
        self.checkBox_5.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_122.addWidget(self.checkBox_5)

        self.checkBox_6 = QCheckBox(self.frame_133)
        self.checkBox_6.setObjectName(u"checkBox_6")
        self.checkBox_6.setMinimumSize(QSize(500, 100))
        self.checkBox_6.setMaximumSize(QSize(500, 16777215))
        self.checkBox_6.setFont(font19)
        self.checkBox_6.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_122.addWidget(self.checkBox_6)


        self.horizontalLayout_14.addWidget(self.frame_133, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_134 = QFrame(self.frame_131)
        self.frame_134.setObjectName(u"frame_134")
        self.frame_134.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_134.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_134.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_123 = QVBoxLayout(self.frame_134)
        self.verticalLayout_123.setObjectName(u"verticalLayout_123")
        self.checkBox_7 = QCheckBox(self.frame_134)
        self.checkBox_7.setObjectName(u"checkBox_7")
        self.checkBox_7.setMinimumSize(QSize(500, 100))
        self.checkBox_7.setMaximumSize(QSize(500, 16777215))
        self.checkBox_7.setFont(font19)
        self.checkBox_7.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_123.addWidget(self.checkBox_7)

        self.checkBox_2 = QCheckBox(self.frame_134)
        self.checkBox_2.setObjectName(u"checkBox_2")
        self.checkBox_2.setMinimumSize(QSize(500, 100))
        self.checkBox_2.setMaximumSize(QSize(500, 16777215))
        self.checkBox_2.setFont(font19)
        self.checkBox_2.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.checkBox_2.setText(u"\u0420\u0430\u0431\u043e\u0442\u0430 \u043d\u0430 \u043e\u0442\u043a\u0440\u044b\u0442\u043e\u043c \u0432\u043e\u0437\u0434\u0443\u0445\u0435\n"
"(\u0441\u0442\u0440\u043e\u0438\u0442\u0435\u043b\u0438, \u0444\u0435\u0440\u043c\u0435\u0440\u044b, \u043a\u0443\u0440\u044c\u0435\u0440\u044b)")

        self.verticalLayout_123.addWidget(self.checkBox_2)

        self.checkBox_8 = QCheckBox(self.frame_134)
        self.checkBox_8.setObjectName(u"checkBox_8")
        self.checkBox_8.setMinimumSize(QSize(500, 100))
        self.checkBox_8.setMaximumSize(QSize(500, 16777215))
        self.checkBox_8.setFont(font19)
        self.checkBox_8.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_123.addWidget(self.checkBox_8)


        self.horizontalLayout_14.addWidget(self.frame_134, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_120.addWidget(self.frame_131)

        self.frame_132 = QFrame(self._3_1anamnez)
        self.frame_132.setObjectName(u"frame_132")
        self.frame_132.setMaximumSize(QSize(16777215, 100))
        self.frame_132.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_132.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.frame_132)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.push_backButton_8 = QPushButton(self.frame_132)
        self.push_backButton_8.setObjectName(u"push_backButton_8")
        self.push_backButton_8.setMinimumSize(QSize(300, 70))
        self.push_backButton_8.setMaximumSize(QSize(80, 16777215))
        self.push_backButton_8.setFont(font10)
        self.push_backButton_8.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_11.addWidget(self.push_backButton_8)

        self.horizontalSpacer_8 = QSpacerItem(21, 19, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_8)

        self.pushButton_9 = QPushButton(self.frame_132)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setMinimumSize(QSize(300, 70))
        self.pushButton_9.setMaximumSize(QSize(80, 16777215))
        self.pushButton_9.setFont(font10)
        self.pushButton_9.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_11.addWidget(self.pushButton_9)


        self.verticalLayout_120.addWidget(self.frame_132)

        self.stackedWidget.addWidget(self._3_1anamnez)
        self._8_1anamn_2 = QWidget()
        self._8_1anamn_2.setObjectName(u"_8_1anamn_2")
        self.verticalLayout_124 = QVBoxLayout(self._8_1anamn_2)
        self.verticalLayout_124.setObjectName(u"verticalLayout_124")
        self.frame_135 = QFrame(self._8_1anamn_2)
        self.frame_135.setObjectName(u"frame_135")
        self.frame_135.setMinimumSize(QSize(0, 150))
        self.frame_135.setMaximumSize(QSize(16777215, 100))
        font20 = QFont()
        font20.setWeight(QFont.Thin)
        self.frame_135.setFont(font20)
        self.frame_135.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_135.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_135.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_125 = QVBoxLayout(self.frame_135)
        self.verticalLayout_125.setObjectName(u"verticalLayout_125")
        self.label_58 = QLabel(self.frame_135)
        self.label_58.setObjectName(u"label_58")
        font21 = QFont()
        font21.setPointSize(40)
        self.label_58.setFont(font21)

        self.verticalLayout_125.addWidget(self.label_58, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_124.addWidget(self.frame_135)

        self.frame_136 = QFrame(self._8_1anamn_2)
        self.frame_136.setObjectName(u"frame_136")
        self.frame_136.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_136.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_136.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_48 = QHBoxLayout(self.frame_136)
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.frame_137 = QFrame(self.frame_136)
        self.frame_137.setObjectName(u"frame_137")
        self.frame_137.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_137.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_137.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_126 = QVBoxLayout(self.frame_137)
        self.verticalLayout_126.setObjectName(u"verticalLayout_126")
        self.checkBox_18 = QCheckBox(self.frame_137)
        self.checkBox_18.setObjectName(u"checkBox_18")
        self.checkBox_18.setMinimumSize(QSize(600, 100))
        font22 = QFont()
        font22.setPointSize(17)
        self.checkBox_18.setFont(font22)
        self.checkBox_18.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_126.addWidget(self.checkBox_18, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_17 = QCheckBox(self.frame_137)
        self.checkBox_17.setObjectName(u"checkBox_17")
        self.checkBox_17.setMinimumSize(QSize(600, 100))
        self.checkBox_17.setFont(font22)
        self.checkBox_17.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_126.addWidget(self.checkBox_17, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_16 = QCheckBox(self.frame_137)
        self.checkBox_16.setObjectName(u"checkBox_16")
        self.checkBox_16.setMinimumSize(QSize(600, 100))
        self.checkBox_16.setFont(font22)
        self.checkBox_16.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_126.addWidget(self.checkBox_16, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_9 = QCheckBox(self.frame_137)
        self.checkBox_9.setObjectName(u"checkBox_9")
        self.checkBox_9.setMinimumSize(QSize(600, 100))
        self.checkBox_9.setFont(font22)
        self.checkBox_9.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_126.addWidget(self.checkBox_9, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_10 = QCheckBox(self.frame_137)
        self.checkBox_10.setObjectName(u"checkBox_10")
        self.checkBox_10.setMinimumSize(QSize(600, 100))
        self.checkBox_10.setFont(font22)
        self.checkBox_10.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_126.addWidget(self.checkBox_10, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_48.addWidget(self.frame_137)

        self.frame_138 = QFrame(self.frame_136)
        self.frame_138.setObjectName(u"frame_138")
        self.frame_138.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_138.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_138.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_127 = QVBoxLayout(self.frame_138)
        self.verticalLayout_127.setObjectName(u"verticalLayout_127")
        self.checkBox_14 = QCheckBox(self.frame_138)
        self.checkBox_14.setObjectName(u"checkBox_14")
        self.checkBox_14.setMinimumSize(QSize(650, 100))
        self.checkBox_14.setFont(font22)
        self.checkBox_14.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_127.addWidget(self.checkBox_14, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_12 = QCheckBox(self.frame_138)
        self.checkBox_12.setObjectName(u"checkBox_12")
        self.checkBox_12.setMinimumSize(QSize(650, 100))
        self.checkBox_12.setFont(font22)
        self.checkBox_12.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_127.addWidget(self.checkBox_12, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_15 = QCheckBox(self.frame_138)
        self.checkBox_15.setObjectName(u"checkBox_15")
        self.checkBox_15.setMinimumSize(QSize(650, 100))
        self.checkBox_15.setFont(font22)
        self.checkBox_15.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_127.addWidget(self.checkBox_15, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_11 = QCheckBox(self.frame_138)
        self.checkBox_11.setObjectName(u"checkBox_11")
        self.checkBox_11.setMinimumSize(QSize(650, 100))
        self.checkBox_11.setFont(font22)
        self.checkBox_11.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_127.addWidget(self.checkBox_11, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_13 = QCheckBox(self.frame_138)
        self.checkBox_13.setObjectName(u"checkBox_13")
        self.checkBox_13.setMinimumSize(QSize(650, 100))
        self.checkBox_13.setFont(font22)
        self.checkBox_13.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_127.addWidget(self.checkBox_13, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_48.addWidget(self.frame_138)


        self.verticalLayout_124.addWidget(self.frame_136)

        self.frame_139 = QFrame(self._8_1anamn_2)
        self.frame_139.setObjectName(u"frame_139")
        self.frame_139.setMaximumSize(QSize(16777215, 100))
        self.frame_139.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_139.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_139.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_49 = QHBoxLayout(self.frame_139)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.push_backButton_18 = QPushButton(self.frame_139)
        self.push_backButton_18.setObjectName(u"push_backButton_18")
        self.push_backButton_18.setMinimumSize(QSize(0, 80))
        self.push_backButton_18.setMaximumSize(QSize(650, 16777215))
        self.push_backButton_18.setFont(font2)
        self.push_backButton_18.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_49.addWidget(self.push_backButton_18)

        self.pushButton_12 = QPushButton(self.frame_139)
        self.pushButton_12.setObjectName(u"pushButton_12")
        self.pushButton_12.setMinimumSize(QSize(0, 80))
        self.pushButton_12.setMaximumSize(QSize(650, 16777215))
        self.pushButton_12.setFont(font2)
        self.pushButton_12.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_49.addWidget(self.pushButton_12)


        self.verticalLayout_124.addWidget(self.frame_139)

        self.stackedWidget.addWidget(self._8_1anamn_2)
        self._9_1regist = QWidget()
        self._9_1regist.setObjectName(u"_9_1regist")
        self.verticalLayout_128 = QVBoxLayout(self._9_1regist)
        self.verticalLayout_128.setObjectName(u"verticalLayout_128")
        self.frame_140 = QFrame(self._9_1regist)
        self.frame_140.setObjectName(u"frame_140")
        self.frame_140.setMaximumSize(QSize(16777215, 100))
        self.frame_140.setStyleSheet(u"")
        self.frame_140.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_140.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_130 = QVBoxLayout(self.frame_140)
        self.verticalLayout_130.setObjectName(u"verticalLayout_130")
        self.label_59 = QLabel(self.frame_140)
        self.label_59.setObjectName(u"label_59")
        font23 = QFont()
        font23.setPointSize(35)
        self.label_59.setFont(font23)
        self.label_59.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_130.addWidget(self.label_59, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_128.addWidget(self.frame_140)

        self.frame_142 = QFrame(self._9_1regist)
        self.frame_142.setObjectName(u"frame_142")
        self.frame_142.setMaximumSize(QSize(16777215, 600))
        self.frame_142.setStyleSheet(u"")
        self.frame_142.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_142.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_43 = QHBoxLayout(self.frame_142)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalSpacer_10 = QSpacerItem(119, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_43.addItem(self.horizontalSpacer_10)

        self.label_74 = QLabel(self.frame_142)
        self.label_74.setObjectName(u"label_74")
        self.label_74.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")
        self.label_74.setPixmap(QPixmap(u"../../skin_cancer_recognition/result.jpg"))

        self.horizontalLayout_43.addWidget(self.label_74)

        self.frame_74 = QFrame(self.frame_142)
        self.frame_74.setObjectName(u"frame_74")
        self.frame_74.setMinimumSize(QSize(200, 0))
        self.frame_74.setMaximumSize(QSize(450, 300))
        self.frame_74.setStyleSheet(u"QFrame {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"background-color:;\n"
"	background-color: rgb(19, 46, 60);\n"
"\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 50px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")
        self.frame_74.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_74.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_56 = QVBoxLayout(self.frame_74)
        self.verticalLayout_56.setObjectName(u"verticalLayout_56")
        self.label_29 = QLabel(self.frame_74)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setFont(font7)
        self.label_29.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")

        self.verticalLayout_56.addWidget(self.label_29, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.textEdit = QTextEdit(self.frame_74)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setFont(font4)
        self.textEdit.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")

        self.verticalLayout_56.addWidget(self.textEdit)


        self.horizontalLayout_43.addWidget(self.frame_74)

        self.horizontalSpacer_9 = QSpacerItem(90, 5, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_43.addItem(self.horizontalSpacer_9)

        self.frame_75 = QFrame(self.frame_142)
        self.frame_75.setObjectName(u"frame_75")
        self.frame_75.setMinimumSize(QSize(200, 0))
        self.frame_75.setMaximumSize(QSize(500, 300))
        self.frame_75.setStyleSheet(u"QFrame {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"background-color:;\n"
"	background-color: rgb(19, 46, 60);\n"
"\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 50px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")
        self.frame_75.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_75.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_55 = QVBoxLayout(self.frame_75)
        self.verticalLayout_55.setObjectName(u"verticalLayout_55")
        self.label_2 = QLabel(self.frame_75)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setFont(font7)
        self.label_2.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")

        self.verticalLayout_55.addWidget(self.label_2, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.textEdit_2 = QTextEdit(self.frame_75)
        self.textEdit_2.setObjectName(u"textEdit_2")
        self.textEdit_2.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")

        self.verticalLayout_55.addWidget(self.textEdit_2)


        self.horizontalLayout_43.addWidget(self.frame_75)


        self.verticalLayout_128.addWidget(self.frame_142)

        self.frame_143 = QFrame(self._9_1regist)
        self.frame_143.setObjectName(u"frame_143")
        self.frame_143.setMaximumSize(QSize(16777215, 252))
        self.frame_143.setStyleSheet(u"QFrame {\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"background-color:;\n"
"	background-color: rgb(19, 46, 60);\n"
"\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 50px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")
        self.frame_143.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_143.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_129 = QVBoxLayout(self.frame_143)
        self.verticalLayout_129.setObjectName(u"verticalLayout_129")
        self.frame_141 = QFrame(self.frame_143)
        self.frame_141.setObjectName(u"frame_141")
        self.frame_141.setMaximumSize(QSize(16777215, 80))
        self.frame_141.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);\n"
"border-color: rgba(30, 70, 91, 0);")
        self.frame_141.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_141.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_131 = QVBoxLayout(self.frame_141)
        self.verticalLayout_131.setObjectName(u"verticalLayout_131")
        self.label_60 = QLabel(self.frame_141)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setFont(font23)
        self.label_60.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")

        self.verticalLayout_131.addWidget(self.label_60, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_129.addWidget(self.frame_141)

        self.frame_144 = QFrame(self.frame_143)
        self.frame_144.setObjectName(u"frame_144")
        self.frame_144.setStyleSheet(u"border-color: rgba(30, 70, 91, 0);")
        self.frame_144.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_144.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_50 = QHBoxLayout(self.frame_144)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.pushButton_11 = QPushButton(self.frame_144)
        self.pushButton_11.setObjectName(u"pushButton_11")
        self.pushButton_11.setMinimumSize(QSize(0, 100))
        self.pushButton_11.setMaximumSize(QSize(500, 16777215))
        self.pushButton_11.setFont(font23)
        self.pushButton_11.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 50px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_50.addWidget(self.pushButton_11)

        self.pushButton_13 = QPushButton(self.frame_144)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setMinimumSize(QSize(0, 100))
        self.pushButton_13.setMaximumSize(QSize(500, 16777215))
        self.pushButton_13.setFont(font23)
        self.pushButton_13.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 50px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_50.addWidget(self.pushButton_13)


        self.verticalLayout_129.addWidget(self.frame_144)


        self.verticalLayout_128.addWidget(self.frame_143)

        self.stackedWidget.addWidget(self._9_1regist)
        self._9_2nevus = QWidget()
        self._9_2nevus.setObjectName(u"_9_2nevus")
        self.verticalLayout_133 = QVBoxLayout(self._9_2nevus)
        self.verticalLayout_133.setObjectName(u"verticalLayout_133")
        self.frame_145 = QFrame(self._9_2nevus)
        self.frame_145.setObjectName(u"frame_145")
        self.frame_145.setMaximumSize(QSize(16777215, 100))
        font24 = QFont()
        font24.setPointSize(13)
        self.frame_145.setFont(font24)
        self.frame_145.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_145.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_145.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_134 = QVBoxLayout(self.frame_145)
        self.verticalLayout_134.setObjectName(u"verticalLayout_134")
        self.label_76 = QLabel(self.frame_145)
        self.label_76.setObjectName(u"label_76")
        font25 = QFont()
        font25.setPointSize(45)
        self.label_76.setFont(font25)

        self.verticalLayout_134.addWidget(self.label_76, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_133.addWidget(self.frame_145)

        self.frame_146 = QFrame(self._9_2nevus)
        self.frame_146.setObjectName(u"frame_146")
        self.frame_146.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_146.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_146.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_41 = QHBoxLayout(self.frame_146)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.frame_77 = QFrame(self.frame_146)
        self.frame_77.setObjectName(u"frame_77")
        self.frame_77.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_77.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_77.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_60 = QVBoxLayout(self.frame_77)
        self.verticalLayout_60.setObjectName(u"verticalLayout_60")
        self.checkBox_22 = QCheckBox(self.frame_77)
        self.checkBox_22.setObjectName(u"checkBox_22")
        self.checkBox_22.setMinimumSize(QSize(650, 100))
        self.checkBox_22.setFont(font8)
        self.checkBox_22.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_60.addWidget(self.checkBox_22, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_23 = QCheckBox(self.frame_77)
        self.checkBox_23.setObjectName(u"checkBox_23")
        self.checkBox_23.setMinimumSize(QSize(650, 100))
        self.checkBox_23.setFont(font8)
        self.checkBox_23.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_60.addWidget(self.checkBox_23, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_27 = QCheckBox(self.frame_77)
        self.checkBox_27.setObjectName(u"checkBox_27")
        self.checkBox_27.setMinimumSize(QSize(650, 100))
        self.checkBox_27.setFont(font8)
        self.checkBox_27.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_60.addWidget(self.checkBox_27, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_32 = QCheckBox(self.frame_77)
        self.checkBox_32.setObjectName(u"checkBox_32")
        self.checkBox_32.setMinimumSize(QSize(650, 100))
        self.checkBox_32.setFont(font8)
        self.checkBox_32.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_60.addWidget(self.checkBox_32, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_26 = QCheckBox(self.frame_77)
        self.checkBox_26.setObjectName(u"checkBox_26")
        self.checkBox_26.setMinimumSize(QSize(650, 100))
        self.checkBox_26.setFont(font8)
        self.checkBox_26.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_60.addWidget(self.checkBox_26, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_41.addWidget(self.frame_77)

        self.frame_78 = QFrame(self.frame_146)
        self.frame_78.setObjectName(u"frame_78")
        self.frame_78.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_78.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_78.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_61 = QVBoxLayout(self.frame_78)
        self.verticalLayout_61.setObjectName(u"verticalLayout_61")
        self.checkBox_29 = QCheckBox(self.frame_78)
        self.checkBox_29.setObjectName(u"checkBox_29")
        self.checkBox_29.setMinimumSize(QSize(680, 100))
        self.checkBox_29.setFont(font8)
        self.checkBox_29.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_61.addWidget(self.checkBox_29, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_28 = QCheckBox(self.frame_78)
        self.checkBox_28.setObjectName(u"checkBox_28")
        self.checkBox_28.setMinimumSize(QSize(680, 100))
        self.checkBox_28.setFont(font8)
        self.checkBox_28.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_61.addWidget(self.checkBox_28, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_20 = QCheckBox(self.frame_78)
        self.checkBox_20.setObjectName(u"checkBox_20")
        self.checkBox_20.setMinimumSize(QSize(680, 100))
        self.checkBox_20.setFont(font8)
        self.checkBox_20.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_61.addWidget(self.checkBox_20, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_21 = QCheckBox(self.frame_78)
        self.checkBox_21.setObjectName(u"checkBox_21")
        self.checkBox_21.setMinimumSize(QSize(680, 100))
        self.checkBox_21.setFont(font8)
        self.checkBox_21.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_61.addWidget(self.checkBox_21, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_24 = QCheckBox(self.frame_78)
        self.checkBox_24.setObjectName(u"checkBox_24")
        self.checkBox_24.setMinimumSize(QSize(680, 100))
        self.checkBox_24.setFont(font8)
        self.checkBox_24.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_61.addWidget(self.checkBox_24, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_41.addWidget(self.frame_78)


        self.verticalLayout_133.addWidget(self.frame_146)

        self.frame_151 = QFrame(self._9_2nevus)
        self.frame_151.setObjectName(u"frame_151")
        self.frame_151.setMaximumSize(QSize(16777215, 100))
        self.frame_151.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_151.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_151.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_55 = QHBoxLayout(self.frame_151)
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.push_backButton_19 = QPushButton(self.frame_151)
        self.push_backButton_19.setObjectName(u"push_backButton_19")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.push_backButton_19.sizePolicy().hasHeightForWidth())
        self.push_backButton_19.setSizePolicy(sizePolicy1)
        self.push_backButton_19.setMinimumSize(QSize(450, 70))
        self.push_backButton_19.setMaximumSize(QSize(550, 100))
        font26 = QFont()
        font26.setFamilies([u"DejaVu Sans"])
        font26.setPointSize(30)
        self.push_backButton_19.setFont(font26)
        self.push_backButton_19.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_55.addWidget(self.push_backButton_19)

        self.pushButton_15 = QPushButton(self.frame_151)
        self.pushButton_15.setObjectName(u"pushButton_15")
        sizePolicy1.setHeightForWidth(self.pushButton_15.sizePolicy().hasHeightForWidth())
        self.pushButton_15.setSizePolicy(sizePolicy1)
        self.pushButton_15.setMinimumSize(QSize(450, 70))
        self.pushButton_15.setMaximumSize(QSize(550, 100))
        self.pushButton_15.setFont(font26)
        self.pushButton_15.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_55.addWidget(self.pushButton_15)


        self.verticalLayout_133.addWidget(self.frame_151)

        self.stackedWidget.addWidget(self._9_2nevus)
        self._9_23nevus = QWidget()
        self._9_23nevus.setObjectName(u"_9_23nevus")
        self.verticalLayout_59 = QVBoxLayout(self._9_23nevus)
        self.verticalLayout_59.setObjectName(u"verticalLayout_59")
        self.frame_72 = QFrame(self._9_23nevus)
        self.frame_72.setObjectName(u"frame_72")
        self.frame_72.setMaximumSize(QSize(16777215, 100))
        self.frame_72.setStyleSheet(u"background-color: rgb(30, 70, 91, 0);")
        self.frame_72.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_72.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_44 = QHBoxLayout(self.frame_72)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.label_103 = QLabel(self.frame_72)
        self.label_103.setObjectName(u"label_103")
        self.label_103.setFont(font25)

        self.horizontalLayout_44.addWidget(self.label_103, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_59.addWidget(self.frame_72)

        self.frame_73 = QFrame(self._9_23nevus)
        self.frame_73.setObjectName(u"frame_73")
        self.frame_73.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_73.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_73.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_42 = QHBoxLayout(self.frame_73)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.frame_79 = QFrame(self.frame_73)
        self.frame_79.setObjectName(u"frame_79")
        self.frame_79.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_79.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_79.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_62 = QVBoxLayout(self.frame_79)
        self.verticalLayout_62.setObjectName(u"verticalLayout_62")
        self.checkBox_43 = QCheckBox(self.frame_79)
        self.checkBox_43.setObjectName(u"checkBox_43")
        self.checkBox_43.setMinimumSize(QSize(650, 100))
        font27 = QFont()
        font27.setPointSize(16)
        self.checkBox_43.setFont(font27)
        self.checkBox_43.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_62.addWidget(self.checkBox_43, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_40 = QCheckBox(self.frame_79)
        self.checkBox_40.setObjectName(u"checkBox_40")
        self.checkBox_40.setMinimumSize(QSize(650, 100))
        self.checkBox_40.setFont(font27)
        self.checkBox_40.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_62.addWidget(self.checkBox_40, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_38 = QCheckBox(self.frame_79)
        self.checkBox_38.setObjectName(u"checkBox_38")
        self.checkBox_38.setMinimumSize(QSize(650, 100))
        self.checkBox_38.setFont(font27)
        self.checkBox_38.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_62.addWidget(self.checkBox_38, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_42.addWidget(self.frame_79)

        self.frame_81 = QFrame(self.frame_73)
        self.frame_81.setObjectName(u"frame_81")
        self.frame_81.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_81.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_81.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_63 = QVBoxLayout(self.frame_81)
        self.verticalLayout_63.setObjectName(u"verticalLayout_63")
        self.checkBox_41 = QCheckBox(self.frame_81)
        self.checkBox_41.setObjectName(u"checkBox_41")
        self.checkBox_41.setMinimumSize(QSize(550, 100))
        self.checkBox_41.setFont(font27)
        self.checkBox_41.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_63.addWidget(self.checkBox_41, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_39 = QCheckBox(self.frame_81)
        self.checkBox_39.setObjectName(u"checkBox_39")
        self.checkBox_39.setMinimumSize(QSize(550, 100))
        self.checkBox_39.setFont(font27)
        self.checkBox_39.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_63.addWidget(self.checkBox_39, 0, Qt.AlignmentFlag.AlignHCenter)

        self.checkBox_37 = QCheckBox(self.frame_81)
        self.checkBox_37.setObjectName(u"checkBox_37")
        self.checkBox_37.setMinimumSize(QSize(550, 100))
        self.checkBox_37.setFont(font27)
        self.checkBox_37.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_63.addWidget(self.checkBox_37, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_42.addWidget(self.frame_81)


        self.verticalLayout_59.addWidget(self.frame_73)

        self.frame_85 = QFrame(self._9_23nevus)
        self.frame_85.setObjectName(u"frame_85")
        self.frame_85.setMaximumSize(QSize(16777215, 150))
        self.frame_85.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_85.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_85.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_64 = QVBoxLayout(self.frame_85)
        self.verticalLayout_64.setObjectName(u"verticalLayout_64")
        self.checkBox_42 = QCheckBox(self.frame_85)
        self.checkBox_42.setObjectName(u"checkBox_42")
        self.checkBox_42.setMinimumSize(QSize(900, 100))
        self.checkBox_42.setFont(font27)
        self.checkBox_42.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_64.addWidget(self.checkBox_42, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_59.addWidget(self.frame_85)

        self.frame_76 = QFrame(self._9_23nevus)
        self.frame_76.setObjectName(u"frame_76")
        self.frame_76.setMaximumSize(QSize(16777215, 120))
        self.frame_76.setStyleSheet(u"background-color: rgba(30, 70, 91, 0);")
        self.frame_76.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_76.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_52 = QHBoxLayout(self.frame_76)
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.push_backButton_20 = QPushButton(self.frame_76)
        self.push_backButton_20.setObjectName(u"push_backButton_20")
        sizePolicy1.setHeightForWidth(self.push_backButton_20.sizePolicy().hasHeightForWidth())
        self.push_backButton_20.setSizePolicy(sizePolicy1)
        self.push_backButton_20.setMinimumSize(QSize(450, 70))
        self.push_backButton_20.setMaximumSize(QSize(550, 100))
        self.push_backButton_20.setFont(font26)
        self.push_backButton_20.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_52.addWidget(self.push_backButton_20)

        self.pushButton_18 = QPushButton(self.frame_76)
        self.pushButton_18.setObjectName(u"pushButton_18")
        sizePolicy1.setHeightForWidth(self.pushButton_18.sizePolicy().hasHeightForWidth())
        self.pushButton_18.setSizePolicy(sizePolicy1)
        self.pushButton_18.setMinimumSize(QSize(450, 70))
        self.pushButton_18.setMaximumSize(QSize(550, 100))
        self.pushButton_18.setFont(font26)
        self.pushButton_18.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_52.addWidget(self.pushButton_18)


        self.verticalLayout_59.addWidget(self.frame_76)

        self.stackedWidget.addWidget(self._9_23nevus)
        self._4_Xray = QWidget()
        self._4_Xray.setObjectName(u"_4_Xray")
        self._4_Xray.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.verticalLayout_6 = QVBoxLayout(self._4_Xray)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.frame_82 = QFrame(self._4_Xray)
        self.frame_82.setObjectName(u"frame_82")
        self.frame_82.setMaximumSize(QSize(16777215, 100))
        self.frame_82.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_82.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.frame_82)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.label_4 = QLabel(self.frame_82)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(16777215, 70))
        self.label_4.setFont(font14)
        self.label_4.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_11.addWidget(self.label_4, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_6.addWidget(self.frame_82)

        self.frame_83 = QFrame(self._4_Xray)
        self.frame_83.setObjectName(u"frame_83")
        self.frame_83.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_83.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_30 = QHBoxLayout(self.frame_83)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.frame_51 = QFrame(self.frame_83)
        self.frame_51.setObjectName(u"frame_51")
        self.frame_51.setMaximumSize(QSize(478, 16777215))
        self.frame_51.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_51.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.frame_51)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.label_28 = QLabel(self.frame_51)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setMinimumSize(QSize(500, 0))
        self.label_28.setMaximumSize(QSize(700, 400))
        self.label_28.setStyleSheet(u"")
        self.label_28.setPixmap(QPixmap(u":/images/src/images/body_1.png"))
        self.label_28.setScaledContents(True)

        self.horizontalLayout_20.addWidget(self.label_28)


        self.horizontalLayout_30.addWidget(self.frame_51)

        self.frame_2 = QFrame(self.frame_83)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMinimumSize(QSize(352, 0))
        self.frame_2.setMaximumSize(QSize(200, 16777215))
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frame_2)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.pushButton_head = QPushButton(self.frame_2)
        self.pushButton_head.setObjectName(u"pushButton_head")
        self.pushButton_head.setMinimumSize(QSize(300, 70))
        self.pushButton_head.setFont(font16)
        self.pushButton_head.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_10.addWidget(self.pushButton_head, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_neck = QPushButton(self.frame_2)
        self.Button_neck.setObjectName(u"Button_neck")
        self.Button_neck.setMinimumSize(QSize(300, 70))
        self.Button_neck.setFont(font2)
        self.Button_neck.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_10.addWidget(self.Button_neck, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_chest = QPushButton(self.frame_2)
        self.Button_chest.setObjectName(u"Button_chest")
        self.Button_chest.setMinimumSize(QSize(300, 70))
        self.Button_chest.setFont(font2)
        self.Button_chest.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_10.addWidget(self.Button_chest, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_belly = QPushButton(self.frame_2)
        self.Button_belly.setObjectName(u"Button_belly")
        self.Button_belly.setMinimumSize(QSize(300, 70))
        self.Button_belly.setFont(font2)
        self.Button_belly.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_10.addWidget(self.Button_belly, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_back = QPushButton(self.frame_2)
        self.Button_back.setObjectName(u"Button_back")
        self.Button_back.setMinimumSize(QSize(300, 70))
        self.Button_back.setFont(font2)
        self.Button_back.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_10.addWidget(self.Button_back, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_30.addWidget(self.frame_2, 0, Qt.AlignmentFlag.AlignLeft)

        self.frame_71 = QFrame(self.frame_83)
        self.frame_71.setObjectName(u"frame_71")
        self.frame_71.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_71.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_71)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.Box_Skin_folds = QComboBox(self.frame_71)
        self.Box_Skin_folds.addItem("")
        self.Box_Skin_folds.addItem("")
        self.Box_Skin_folds.addItem("")
        self.Box_Skin_folds.addItem("")
        self.Box_Skin_folds.setObjectName(u"Box_Skin_folds")
        self.Box_Skin_folds.setMinimumSize(QSize(300, 70))
        self.Box_Skin_folds.setMaximumSize(QSize(500, 16777215))
        self.Box_Skin_folds.setFont(font10)
        self.Box_Skin_folds.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_4.addWidget(self.Box_Skin_folds)

        self.Box_Clinically = QComboBox(self.frame_71)
        self.Box_Clinically.addItem("")
        self.Box_Clinically.addItem("")
        self.Box_Clinically.addItem("")
        self.Box_Clinically.setObjectName(u"Box_Clinically")
        self.Box_Clinically.setMinimumSize(QSize(300, 70))
        self.Box_Clinically.setMaximumSize(QSize(500, 16777215))
        self.Box_Clinically.setFont(font10)
        self.Box_Clinically.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_4.addWidget(self.Box_Clinically)

        self.Box_Children = QComboBox(self.frame_71)
        self.Box_Children.addItem("")
        self.Box_Children.addItem("")
        self.Box_Children.addItem("")
        self.Box_Children.setObjectName(u"Box_Children")
        self.Box_Children.setMinimumSize(QSize(300, 70))
        self.Box_Children.setMaximumSize(QSize(500, 16777215))
        self.Box_Children.setFont(font10)
        self.Box_Children.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_4.addWidget(self.Box_Children)

        self.Button_upper = QPushButton(self.frame_71)
        self.Button_upper.setObjectName(u"Button_upper")
        self.Button_upper.setMinimumSize(QSize(500, 70))
        self.Button_upper.setMaximumSize(QSize(500, 16777215))
        self.Button_upper.setFont(font10)
        self.Button_upper.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_4.addWidget(self.Button_upper, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_lower = QPushButton(self.frame_71)
        self.Button_lower.setObjectName(u"Button_lower")
        self.Button_lower.setMinimumSize(QSize(500, 70))
        self.Button_lower.setMaximumSize(QSize(500, 16777215))
        self.Button_lower.setFont(font10)
        self.Button_lower.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_4.addWidget(self.Button_lower, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_Buttocks = QPushButton(self.frame_71)
        self.Button_Buttocks.setObjectName(u"Button_Buttocks")
        self.Button_Buttocks.setMinimumSize(QSize(500, 70))
        self.Button_Buttocks.setFont(font10)
        self.Button_Buttocks.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_4.addWidget(self.Button_Buttocks, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_30.addWidget(self.frame_71)


        self.verticalLayout_6.addWidget(self.frame_83, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_84 = QFrame(self._4_Xray)
        self.frame_84.setObjectName(u"frame_84")
        self.frame_84.setMaximumSize(QSize(16777215, 100))
        self.frame_84.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_84.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_84)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.push_backButton_3 = QPushButton(self.frame_84)
        self.push_backButton_3.setObjectName(u"push_backButton_3")
        self.push_backButton_3.setMinimumSize(QSize(300, 70))
        self.push_backButton_3.setFont(font15)
        self.push_backButton_3.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_9.addWidget(self.push_backButton_3, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_6.addWidget(self.frame_84)

        self.stackedWidget.addWidget(self._4_Xray)
        self._4_3_belly = QWidget()
        self._4_3_belly.setObjectName(u"_4_3_belly")
        self.horizontalLayout_64 = QHBoxLayout(self._4_3_belly)
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.frame_166 = QFrame(self._4_3_belly)
        self.frame_166.setObjectName(u"frame_166")
        self.frame_166.setMinimumSize(QSize(0, 700))
        self.frame_166.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_166.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_62 = QHBoxLayout(self.frame_166)
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.frame_167 = QFrame(self.frame_166)
        self.frame_167.setObjectName(u"frame_167")
        self.frame_167.setMaximumSize(QSize(600, 16777215))
        self.frame_167.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_167.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_145 = QVBoxLayout(self.frame_167)
        self.verticalLayout_145.setObjectName(u"verticalLayout_145")
        self.frame_168 = QFrame(self.frame_167)
        self.frame_168.setObjectName(u"frame_168")
        self.frame_168.setMaximumSize(QSize(16777215, 70))
        self.frame_168.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_168.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_146 = QVBoxLayout(self.frame_168)
        self.verticalLayout_146.setObjectName(u"verticalLayout_146")
        self.label_83 = QLabel(self.frame_168)
        self.label_83.setObjectName(u"label_83")
        self.label_83.setFont(font16)
        self.label_83.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_146.addWidget(self.label_83, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_145.addWidget(self.frame_168)

        self.frame_169 = QFrame(self.frame_167)
        self.frame_169.setObjectName(u"frame_169")
        self.frame_169.setMaximumSize(QSize(400, 16777215))
        self.frame_169.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_169.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_63 = QHBoxLayout(self.frame_169)
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.label_84 = QLabel(self.frame_169)
        self.label_84.setObjectName(u"label_84")
        self.label_84.setMaximumSize(QSize(16777215, 450))
        self.label_84.setPixmap(QPixmap(u":/images/src/images/torso.png"))
        self.label_84.setScaledContents(True)

        self.horizontalLayout_63.addWidget(self.label_84, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_145.addWidget(self.frame_169, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_62.addWidget(self.frame_167)

        self.frame_170 = QFrame(self.frame_166)
        self.frame_170.setObjectName(u"frame_170")
        self.frame_170.setMinimumSize(QSize(300, 0))
        self.frame_170.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_170.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_147 = QVBoxLayout(self.frame_170)
        self.verticalLayout_147.setObjectName(u"verticalLayout_147")
        self.frame_171 = QFrame(self.frame_170)
        self.frame_171.setObjectName(u"frame_171")
        self.frame_171.setMaximumSize(QSize(16777215, 60))
        self.frame_171.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_171.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_148 = QVBoxLayout(self.frame_171)
        self.verticalLayout_148.setObjectName(u"verticalLayout_148")
        self.label_85 = QLabel(self.frame_171)
        self.label_85.setObjectName(u"label_85")
        self.label_85.setMaximumSize(QSize(16777215, 70))
        self.label_85.setFont(font16)
        self.label_85.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_148.addWidget(self.label_85, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_147.addWidget(self.frame_171)

        self.frame_172 = QFrame(self.frame_170)
        self.frame_172.setObjectName(u"frame_172")
        self.frame_172.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_172.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_149 = QVBoxLayout(self.frame_172)
        self.verticalLayout_149.setObjectName(u"verticalLayout_149")
        self.Button_Epigastric = QPushButton(self.frame_172)
        self.Button_Epigastric.setObjectName(u"Button_Epigastric")
        self.Button_Epigastric.setMinimumSize(QSize(500, 70))
        self.Button_Epigastric.setMaximumSize(QSize(600, 16777215))
        self.Button_Epigastric.setFont(font10)
        self.Button_Epigastric.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_149.addWidget(self.Button_Epigastric, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Hypochondrium = QComboBox(self.frame_172)
        self.Box_Hypochondrium.addItem("")
        self.Box_Hypochondrium.addItem("")
        self.Box_Hypochondrium.setObjectName(u"Box_Hypochondrium")
        self.Box_Hypochondrium.setMinimumSize(QSize(500, 70))
        self.Box_Hypochondrium.setMaximumSize(QSize(600, 16777215))
        self.Box_Hypochondrium.setFont(font10)
        self.Box_Hypochondrium.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Hypochondrium.setEditable(False)
        self.Box_Hypochondrium.setCurrentText(u"")
        self.Box_Hypochondrium.setMaxVisibleItems(10)
        self.Box_Hypochondrium.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Hypochondrium.setPlaceholderText(u"                           \u041f\u043e\u0434\u0440\u0435\u0431\u0435\u0440\u044c\u0435")

        self.verticalLayout_149.addWidget(self.Box_Hypochondrium, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_umbilical = QPushButton(self.frame_172)
        self.Button_umbilical.setObjectName(u"Button_umbilical")
        self.Button_umbilical.setMinimumSize(QSize(500, 70))
        self.Button_umbilical.setMaximumSize(QSize(600, 16777215))
        self.Button_umbilical.setFont(font10)
        self.Button_umbilical.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_149.addWidget(self.Button_umbilical, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_abdominal = QComboBox(self.frame_172)
        self.Box_abdominal.addItem("")
        self.Box_abdominal.addItem("")
        self.Box_abdominal.setObjectName(u"Box_abdominal")
        self.Box_abdominal.setMinimumSize(QSize(500, 70))
        self.Box_abdominal.setMaximumSize(QSize(600, 16777215))
        self.Box_abdominal.setFont(font10)
        self.Box_abdominal.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_149.addWidget(self.Box_abdominal, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_hypogastric = QPushButton(self.frame_172)
        self.Button_hypogastric.setObjectName(u"Button_hypogastric")
        self.Button_hypogastric.setMinimumSize(QSize(500, 70))
        self.Button_hypogastric.setMaximumSize(QSize(600, 16777215))
        self.Button_hypogastric.setFont(font10)
        self.Button_hypogastric.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_149.addWidget(self.Button_hypogastric, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Iliac = QComboBox(self.frame_172)
        self.Box_Iliac.addItem("")
        self.Box_Iliac.addItem("")
        self.Box_Iliac.setObjectName(u"Box_Iliac")
        self.Box_Iliac.setMinimumSize(QSize(500, 70))
        self.Box_Iliac.setMaximumSize(QSize(600, 16777215))
        self.Box_Iliac.setFont(font10)
        self.Box_Iliac.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_149.addWidget(self.Box_Iliac, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_groin = QComboBox(self.frame_172)
        self.Box_groin.addItem("")
        self.Box_groin.addItem("")
        self.Box_groin.setObjectName(u"Box_groin")
        self.Box_groin.setMinimumSize(QSize(500, 70))
        self.Box_groin.setMaximumSize(QSize(600, 16777215))
        self.Box_groin.setFont(font10)
        self.Box_groin.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_149.addWidget(self.Box_groin, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_41 = QPushButton(self.frame_172)
        self.push_backButton_41.setObjectName(u"push_backButton_41")
        self.push_backButton_41.setMinimumSize(QSize(500, 70))
        font28 = QFont()
        font28.setPointSize(21)
        self.push_backButton_41.setFont(font28)
        self.push_backButton_41.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_149.addWidget(self.push_backButton_41, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_147.addWidget(self.frame_172)


        self.horizontalLayout_62.addWidget(self.frame_170)


        self.horizontalLayout_64.addWidget(self.frame_166)

        self.stackedWidget.addWidget(self._4_3_belly)
        self._4_4_back = QWidget()
        self._4_4_back.setObjectName(u"_4_4_back")
        self.horizontalLayout_67 = QHBoxLayout(self._4_4_back)
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.frame_173 = QFrame(self._4_4_back)
        self.frame_173.setObjectName(u"frame_173")
        self.frame_173.setMinimumSize(QSize(0, 700))
        self.frame_173.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_173.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_65 = QHBoxLayout(self.frame_173)
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.frame_174 = QFrame(self.frame_173)
        self.frame_174.setObjectName(u"frame_174")
        self.frame_174.setMaximumSize(QSize(600, 16777215))
        self.frame_174.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_174.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_150 = QVBoxLayout(self.frame_174)
        self.verticalLayout_150.setObjectName(u"verticalLayout_150")
        self.frame_175 = QFrame(self.frame_174)
        self.frame_175.setObjectName(u"frame_175")
        self.frame_175.setMaximumSize(QSize(16777215, 70))
        self.frame_175.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_175.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_151 = QVBoxLayout(self.frame_175)
        self.verticalLayout_151.setObjectName(u"verticalLayout_151")
        self.label_86 = QLabel(self.frame_175)
        self.label_86.setObjectName(u"label_86")
        self.label_86.setFont(font16)
        self.label_86.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_151.addWidget(self.label_86, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_150.addWidget(self.frame_175)

        self.frame_176 = QFrame(self.frame_174)
        self.frame_176.setObjectName(u"frame_176")
        self.frame_176.setMaximumSize(QSize(400, 16777215))
        self.frame_176.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_176.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_66 = QHBoxLayout(self.frame_176)
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.label_87 = QLabel(self.frame_176)
        self.label_87.setObjectName(u"label_87")
        self.label_87.setMaximumSize(QSize(16777215, 450))
        self.label_87.setPixmap(QPixmap(u":/images/src/images/back.png"))
        self.label_87.setScaledContents(True)

        self.horizontalLayout_66.addWidget(self.label_87, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_150.addWidget(self.frame_176, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_65.addWidget(self.frame_174)

        self.frame_177 = QFrame(self.frame_173)
        self.frame_177.setObjectName(u"frame_177")
        self.frame_177.setMinimumSize(QSize(300, 0))
        self.frame_177.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_177.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_152 = QVBoxLayout(self.frame_177)
        self.verticalLayout_152.setObjectName(u"verticalLayout_152")
        self.frame_178 = QFrame(self.frame_177)
        self.frame_178.setObjectName(u"frame_178")
        self.frame_178.setMaximumSize(QSize(16777215, 60))
        self.frame_178.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_178.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_153 = QVBoxLayout(self.frame_178)
        self.verticalLayout_153.setObjectName(u"verticalLayout_153")
        self.label_88 = QLabel(self.frame_178)
        self.label_88.setObjectName(u"label_88")
        self.label_88.setMaximumSize(QSize(16777215, 70))
        self.label_88.setFont(font16)
        self.label_88.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_153.addWidget(self.label_88, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_152.addWidget(self.frame_178)

        self.frame_179 = QFrame(self.frame_177)
        self.frame_179.setObjectName(u"frame_179")
        self.frame_179.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_179.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_154 = QVBoxLayout(self.frame_179)
        self.verticalLayout_154.setObjectName(u"verticalLayout_154")
        self.Button_Upper = QPushButton(self.frame_179)
        self.Button_Upper.setObjectName(u"Button_Upper")
        self.Button_Upper.setMinimumSize(QSize(500, 70))
        self.Button_Upper.setMaximumSize(QSize(600, 16777215))
        self.Button_Upper.setFont(font10)
        self.Button_Upper.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_154.addWidget(self.Button_Upper, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Scapular_2 = QComboBox(self.frame_179)
        self.Box_Scapular_2.addItem("")
        self.Box_Scapular_2.addItem("")
        self.Box_Scapular_2.setObjectName(u"Box_Scapular_2")
        self.Box_Scapular_2.setMinimumSize(QSize(500, 70))
        self.Box_Scapular_2.setMaximumSize(QSize(600, 16777215))
        self.Box_Scapular_2.setFont(font10)
        self.Box_Scapular_2.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Scapular_2.setEditable(False)
        self.Box_Scapular_2.setCurrentText(u"")
        self.Box_Scapular_2.setMaxVisibleItems(10)
        self.Box_Scapular_2.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Scapular_2.setPlaceholderText(u"                 \u041b\u043e\u043f\u0430\u0442\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c")

        self.verticalLayout_154.addWidget(self.Box_Scapular_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_Lower = QPushButton(self.frame_179)
        self.Button_Lower.setObjectName(u"Button_Lower")
        self.Button_Lower.setMinimumSize(QSize(500, 70))
        self.Button_Lower.setMaximumSize(QSize(600, 16777215))
        self.Button_Lower.setFont(font10)
        self.Button_Lower.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_154.addWidget(self.Button_Lower, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Lumbar = QComboBox(self.frame_179)
        self.Box_Lumbar.addItem("")
        self.Box_Lumbar.addItem("")
        self.Box_Lumbar.setObjectName(u"Box_Lumbar")
        self.Box_Lumbar.setMinimumSize(QSize(500, 70))
        self.Box_Lumbar.setMaximumSize(QSize(600, 16777215))
        self.Box_Lumbar.setFont(font10)
        self.Box_Lumbar.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_154.addWidget(self.Box_Lumbar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_Sacral = QPushButton(self.frame_179)
        self.Button_Sacral.setObjectName(u"Button_Sacral")
        self.Button_Sacral.setMinimumSize(QSize(500, 70))
        self.Button_Sacral.setMaximumSize(QSize(600, 16777215))
        self.Button_Sacral.setFont(font10)
        self.Button_Sacral.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_154.addWidget(self.Button_Sacral, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Lumbosacral = QComboBox(self.frame_179)
        self.Box_Lumbosacral.addItem("")
        self.Box_Lumbosacral.addItem("")
        self.Box_Lumbosacral.setObjectName(u"Box_Lumbosacral")
        self.Box_Lumbosacral.setMinimumSize(QSize(500, 70))
        self.Box_Lumbosacral.setMaximumSize(QSize(500, 16777215))
        self.Box_Lumbosacral.setFont(font10)
        self.Box_Lumbosacral.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_154.addWidget(self.Box_Lumbosacral, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_46 = QPushButton(self.frame_179)
        self.push_backButton_46.setObjectName(u"push_backButton_46")
        self.push_backButton_46.setMinimumSize(QSize(500, 70))
        self.push_backButton_46.setFont(font10)
        self.push_backButton_46.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_154.addWidget(self.push_backButton_46, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_152.addWidget(self.frame_179)


        self.horizontalLayout_65.addWidget(self.frame_177)


        self.horizontalLayout_67.addWidget(self.frame_173)

        self.stackedWidget.addWidget(self._4_4_back)
        self._4_5_upper_limbs = QWidget()
        self._4_5_upper_limbs.setObjectName(u"_4_5_upper_limbs")
        self.horizontalLayout_70 = QHBoxLayout(self._4_5_upper_limbs)
        self.horizontalLayout_70.setObjectName(u"horizontalLayout_70")
        self.frame_180 = QFrame(self._4_5_upper_limbs)
        self.frame_180.setObjectName(u"frame_180")
        self.frame_180.setMinimumSize(QSize(0, 700))
        self.frame_180.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_180.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_68 = QHBoxLayout(self.frame_180)
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.frame_181 = QFrame(self.frame_180)
        self.frame_181.setObjectName(u"frame_181")
        self.frame_181.setMaximumSize(QSize(600, 16777215))
        self.frame_181.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_181.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_155 = QVBoxLayout(self.frame_181)
        self.verticalLayout_155.setObjectName(u"verticalLayout_155")
        self.frame_182 = QFrame(self.frame_181)
        self.frame_182.setObjectName(u"frame_182")
        self.frame_182.setMaximumSize(QSize(16777215, 70))
        self.frame_182.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_182.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_156 = QVBoxLayout(self.frame_182)
        self.verticalLayout_156.setObjectName(u"verticalLayout_156")
        self.label_89 = QLabel(self.frame_182)
        self.label_89.setObjectName(u"label_89")
        self.label_89.setFont(font16)
        self.label_89.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_156.addWidget(self.label_89, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_155.addWidget(self.frame_182)

        self.frame_183 = QFrame(self.frame_181)
        self.frame_183.setObjectName(u"frame_183")
        self.frame_183.setMaximumSize(QSize(400, 16777215))
        self.frame_183.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_183.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_69 = QHBoxLayout(self.frame_183)
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.label_90 = QLabel(self.frame_183)
        self.label_90.setObjectName(u"label_90")
        self.label_90.setMaximumSize(QSize(16777215, 450))
        self.label_90.setPixmap(QPixmap(u":/images/src/images/right_hend.png"))
        self.label_90.setScaledContents(True)

        self.horizontalLayout_69.addWidget(self.label_90, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_155.addWidget(self.frame_183, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_68.addWidget(self.frame_181)

        self.frame_184 = QFrame(self.frame_180)
        self.frame_184.setObjectName(u"frame_184")
        self.frame_184.setMinimumSize(QSize(300, 0))
        self.frame_184.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_184.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_157 = QVBoxLayout(self.frame_184)
        self.verticalLayout_157.setObjectName(u"verticalLayout_157")
        self.frame_185 = QFrame(self.frame_184)
        self.frame_185.setObjectName(u"frame_185")
        self.frame_185.setMaximumSize(QSize(16777215, 60))
        self.frame_185.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_185.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_158 = QVBoxLayout(self.frame_185)
        self.verticalLayout_158.setObjectName(u"verticalLayout_158")
        self.label_91 = QLabel(self.frame_185)
        self.label_91.setObjectName(u"label_91")
        self.label_91.setMaximumSize(QSize(16777215, 70))
        self.label_91.setFont(font16)
        self.label_91.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_158.addWidget(self.label_91, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_157.addWidget(self.frame_185)

        self.frame_186 = QFrame(self.frame_184)
        self.frame_186.setObjectName(u"frame_186")
        self.frame_186.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_186.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_159 = QVBoxLayout(self.frame_186)
        self.verticalLayout_159.setObjectName(u"verticalLayout_159")
        self.Box_Lob_6 = QComboBox(self.frame_186)
        self.Box_Lob_6.addItem("")
        self.Box_Lob_6.addItem("")
        self.Box_Lob_6.addItem("")
        self.Box_Lob_6.addItem("")
        self.Box_Lob_6.setObjectName(u"Box_Lob_6")
        self.Box_Lob_6.setMinimumSize(QSize(0, 70))
        self.Box_Lob_6.setMaximumSize(QSize(500, 16777215))
        self.Box_Lob_6.setFont(font10)
        self.Box_Lob_6.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Lob_6.setEditable(False)
        self.Box_Lob_6.setCurrentText(u"")
        self.Box_Lob_6.setMaxVisibleItems(10)
        self.Box_Lob_6.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Lob_6.setPlaceholderText(u"            \u041f\u043b\u0435\u0447\u043e \u0438 \u043f\u043b\u0435\u0447\u0435\u0432\u043e\u0439 \u0441\u0443\u0441\u0442\u0430\u0432")

        self.verticalLayout_159.addWidget(self.Box_Lob_6, 0, Qt.AlignmentFlag.AlignHCenter)

        self.comboBox_10 = QComboBox(self.frame_186)
        self.comboBox_10.addItem("")
        self.comboBox_10.addItem("")
        self.comboBox_10.addItem("")
        self.comboBox_10.addItem("")
        self.comboBox_10.setObjectName(u"comboBox_10")
        self.comboBox_10.setMinimumSize(QSize(0, 70))
        self.comboBox_10.setMaximumSize(QSize(500, 16777215))
        self.comboBox_10.setFont(font10)
        self.comboBox_10.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_159.addWidget(self.comboBox_10, 0, Qt.AlignmentFlag.AlignHCenter)

        self.comboBox_11 = QComboBox(self.frame_186)
        self.comboBox_11.addItem("")
        self.comboBox_11.addItem("")
        self.comboBox_11.addItem("")
        self.comboBox_11.addItem("")
        self.comboBox_11.addItem("")
        self.comboBox_11.addItem("")
        self.comboBox_11.setObjectName(u"comboBox_11")
        self.comboBox_11.setMinimumSize(QSize(0, 70))
        self.comboBox_11.setMaximumSize(QSize(500, 16777215))
        self.comboBox_11.setFont(font10)
        self.comboBox_11.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_159.addWidget(self.comboBox_11, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_47 = QPushButton(self.frame_186)
        self.push_backButton_47.setObjectName(u"push_backButton_47")
        self.push_backButton_47.setMinimumSize(QSize(500, 70))
        self.push_backButton_47.setFont(font10)
        self.push_backButton_47.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_159.addWidget(self.push_backButton_47, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_157.addWidget(self.frame_186)


        self.horizontalLayout_68.addWidget(self.frame_184)


        self.horizontalLayout_70.addWidget(self.frame_180)

        self.stackedWidget.addWidget(self._4_5_upper_limbs)
        self._4_6_lower_extremities = QWidget()
        self._4_6_lower_extremities.setObjectName(u"_4_6_lower_extremities")
        self.horizontalLayout_73 = QHBoxLayout(self._4_6_lower_extremities)
        self.horizontalLayout_73.setObjectName(u"horizontalLayout_73")
        self.frame_187 = QFrame(self._4_6_lower_extremities)
        self.frame_187.setObjectName(u"frame_187")
        self.frame_187.setMinimumSize(QSize(0, 700))
        self.frame_187.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_187.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_71 = QHBoxLayout(self.frame_187)
        self.horizontalLayout_71.setObjectName(u"horizontalLayout_71")
        self.frame_188 = QFrame(self.frame_187)
        self.frame_188.setObjectName(u"frame_188")
        self.frame_188.setMaximumSize(QSize(600, 16777215))
        self.frame_188.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_188.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_160 = QVBoxLayout(self.frame_188)
        self.verticalLayout_160.setObjectName(u"verticalLayout_160")
        self.frame_189 = QFrame(self.frame_188)
        self.frame_189.setObjectName(u"frame_189")
        self.frame_189.setMaximumSize(QSize(16777215, 70))
        self.frame_189.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_189.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_161 = QVBoxLayout(self.frame_189)
        self.verticalLayout_161.setObjectName(u"verticalLayout_161")
        self.label_92 = QLabel(self.frame_189)
        self.label_92.setObjectName(u"label_92")
        self.label_92.setFont(font16)
        self.label_92.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_161.addWidget(self.label_92, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_160.addWidget(self.frame_189)

        self.frame_190 = QFrame(self.frame_188)
        self.frame_190.setObjectName(u"frame_190")
        self.frame_190.setMaximumSize(QSize(400, 16777215))
        self.frame_190.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_190.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_72 = QHBoxLayout(self.frame_190)
        self.horizontalLayout_72.setObjectName(u"horizontalLayout_72")
        self.label_93 = QLabel(self.frame_190)
        self.label_93.setObjectName(u"label_93")
        self.label_93.setMinimumSize(QSize(0, 600))
        self.label_93.setMaximumSize(QSize(16777215, 16777215))
        self.label_93.setPixmap(QPixmap(u":/images/src/images/right_leg_bg_removed.png.png"))
        self.label_93.setScaledContents(True)

        self.horizontalLayout_72.addWidget(self.label_93, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_160.addWidget(self.frame_190, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_71.addWidget(self.frame_188)

        self.frame_191 = QFrame(self.frame_187)
        self.frame_191.setObjectName(u"frame_191")
        self.frame_191.setMinimumSize(QSize(300, 0))
        self.frame_191.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_191.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_162 = QVBoxLayout(self.frame_191)
        self.verticalLayout_162.setObjectName(u"verticalLayout_162")
        self.frame_192 = QFrame(self.frame_191)
        self.frame_192.setObjectName(u"frame_192")
        self.frame_192.setMaximumSize(QSize(16777215, 60))
        self.frame_192.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_192.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_163 = QVBoxLayout(self.frame_192)
        self.verticalLayout_163.setObjectName(u"verticalLayout_163")
        self.label_94 = QLabel(self.frame_192)
        self.label_94.setObjectName(u"label_94")
        self.label_94.setMaximumSize(QSize(16777215, 70))
        self.label_94.setFont(font16)
        self.label_94.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_163.addWidget(self.label_94, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_162.addWidget(self.frame_192)

        self.frame_193 = QFrame(self.frame_191)
        self.frame_193.setObjectName(u"frame_193")
        self.frame_193.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_193.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_164 = QVBoxLayout(self.frame_193)
        self.verticalLayout_164.setObjectName(u"verticalLayout_164")
        self.Box_Lob_7 = QComboBox(self.frame_193)
        self.Box_Lob_7.addItem("")
        self.Box_Lob_7.addItem("")
        self.Box_Lob_7.addItem("")
        self.Box_Lob_7.addItem("")
        self.Box_Lob_7.addItem("")
        self.Box_Lob_7.addItem("")
        self.Box_Lob_7.setObjectName(u"Box_Lob_7")
        self.Box_Lob_7.setMinimumSize(QSize(0, 70))
        self.Box_Lob_7.setMaximumSize(QSize(600, 16777215))
        font29 = QFont()
        font29.setPointSize(22)
        self.Box_Lob_7.setFont(font29)
        self.Box_Lob_7.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Lob_7.setEditable(False)
        self.Box_Lob_7.setCurrentText(u"")
        self.Box_Lob_7.setMaxVisibleItems(10)
        self.Box_Lob_7.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Lob_7.setPlaceholderText(u"                                      \u0411\u0435\u0434\u0440\u043e")

        self.verticalLayout_164.addWidget(self.Box_Lob_7, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_nose_3 = QComboBox(self.frame_193)
        self.Box_nose_3.addItem("")
        self.Box_nose_3.addItem("")
        self.Box_nose_3.addItem("")
        self.Box_nose_3.addItem("")
        self.Box_nose_3.setObjectName(u"Box_nose_3")
        self.Box_nose_3.setMinimumSize(QSize(0, 70))
        self.Box_nose_3.setMaximumSize(QSize(600, 16777215))
        self.Box_nose_3.setFont(font29)
        self.Box_nose_3.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_nose_3.setDuplicatesEnabled(True)

        self.verticalLayout_164.addWidget(self.Box_nose_3, 0, Qt.AlignmentFlag.AlignHCenter)

        self.comboBox_12 = QComboBox(self.frame_193)
        self.comboBox_12.addItem("")
        self.comboBox_12.addItem("")
        self.comboBox_12.addItem("")
        self.comboBox_12.addItem("")
        self.comboBox_12.setObjectName(u"comboBox_12")
        self.comboBox_12.setMinimumSize(QSize(600, 70))
        self.comboBox_12.setMaximumSize(QSize(600, 16777215))
        self.comboBox_12.setFont(font29)
        self.comboBox_12.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_164.addWidget(self.comboBox_12, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_48 = QPushButton(self.frame_193)
        self.push_backButton_48.setObjectName(u"push_backButton_48")
        self.push_backButton_48.setMinimumSize(QSize(600, 70))
        self.push_backButton_48.setFont(font29)
        self.push_backButton_48.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_164.addWidget(self.push_backButton_48, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_162.addWidget(self.frame_193)


        self.horizontalLayout_71.addWidget(self.frame_191)


        self.horizontalLayout_73.addWidget(self.frame_187)

        self.stackedWidget.addWidget(self._4_6_lower_extremities)
        self._4_7_Buttocks = QWidget()
        self._4_7_Buttocks.setObjectName(u"_4_7_Buttocks")
        self.horizontalLayout_76 = QHBoxLayout(self._4_7_Buttocks)
        self.horizontalLayout_76.setObjectName(u"horizontalLayout_76")
        self.frame_194 = QFrame(self._4_7_Buttocks)
        self.frame_194.setObjectName(u"frame_194")
        self.frame_194.setMinimumSize(QSize(0, 700))
        self.frame_194.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_194.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_74 = QHBoxLayout(self.frame_194)
        self.horizontalLayout_74.setObjectName(u"horizontalLayout_74")
        self.frame_195 = QFrame(self.frame_194)
        self.frame_195.setObjectName(u"frame_195")
        self.frame_195.setMaximumSize(QSize(600, 16777215))
        self.frame_195.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_195.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_165 = QVBoxLayout(self.frame_195)
        self.verticalLayout_165.setObjectName(u"verticalLayout_165")
        self.frame_196 = QFrame(self.frame_195)
        self.frame_196.setObjectName(u"frame_196")
        self.frame_196.setMaximumSize(QSize(16777215, 70))
        self.frame_196.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_196.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_166 = QVBoxLayout(self.frame_196)
        self.verticalLayout_166.setObjectName(u"verticalLayout_166")
        self.label_95 = QLabel(self.frame_196)
        self.label_95.setObjectName(u"label_95")
        self.label_95.setFont(font16)
        self.label_95.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_166.addWidget(self.label_95, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_165.addWidget(self.frame_196)

        self.frame_197 = QFrame(self.frame_195)
        self.frame_197.setObjectName(u"frame_197")
        self.frame_197.setMaximumSize(QSize(400, 16777215))
        self.frame_197.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_197.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_75 = QHBoxLayout(self.frame_197)
        self.horizontalLayout_75.setObjectName(u"horizontalLayout_75")
        self.label_96 = QLabel(self.frame_197)
        self.label_96.setObjectName(u"label_96")
        self.label_96.setMaximumSize(QSize(16777215, 450))
        self.label_96.setPixmap(QPixmap(u":/images/src/images/head.png"))
        self.label_96.setScaledContents(True)

        self.horizontalLayout_75.addWidget(self.label_96, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_165.addWidget(self.frame_197, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_74.addWidget(self.frame_195)

        self.frame_198 = QFrame(self.frame_194)
        self.frame_198.setObjectName(u"frame_198")
        self.frame_198.setMinimumSize(QSize(300, 0))
        self.frame_198.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_198.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_167 = QVBoxLayout(self.frame_198)
        self.verticalLayout_167.setObjectName(u"verticalLayout_167")
        self.frame_199 = QFrame(self.frame_198)
        self.frame_199.setObjectName(u"frame_199")
        self.frame_199.setMaximumSize(QSize(16777215, 60))
        self.frame_199.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_199.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_168 = QVBoxLayout(self.frame_199)
        self.verticalLayout_168.setObjectName(u"verticalLayout_168")
        self.label_97 = QLabel(self.frame_199)
        self.label_97.setObjectName(u"label_97")
        self.label_97.setMaximumSize(QSize(16777215, 70))
        self.label_97.setFont(font16)
        self.label_97.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_168.addWidget(self.label_97, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_167.addWidget(self.frame_199)

        self.frame_200 = QFrame(self.frame_198)
        self.frame_200.setObjectName(u"frame_200")
        self.frame_200.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_200.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_169 = QVBoxLayout(self.frame_200)
        self.verticalLayout_169.setObjectName(u"verticalLayout_169")
        self.Box_Lob_8 = QComboBox(self.frame_200)
        self.Box_Lob_8.addItem("")
        self.Box_Lob_8.addItem("")
        self.Box_Lob_8.addItem("")
        self.Box_Lob_8.addItem("")
        self.Box_Lob_8.addItem("")
        self.Box_Lob_8.addItem("")
        self.Box_Lob_8.setObjectName(u"Box_Lob_8")
        self.Box_Lob_8.setMinimumSize(QSize(500, 70))
        self.Box_Lob_8.setMaximumSize(QSize(500, 16777215))
        self.Box_Lob_8.setFont(font29)
        self.Box_Lob_8.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Lob_8.setEditable(False)
        self.Box_Lob_8.setCurrentText(u"")
        self.Box_Lob_8.setMaxVisibleItems(10)
        self.Box_Lob_8.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Lob_8.setPlaceholderText(u"                 \u042f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c")

        self.verticalLayout_169.addWidget(self.Box_Lob_8, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_nose_4 = QComboBox(self.frame_200)
        self.Box_nose_4.addItem("")
        self.Box_nose_4.addItem("")
        self.Box_nose_4.setObjectName(u"Box_nose_4")
        self.Box_nose_4.setMinimumSize(QSize(500, 70))
        self.Box_nose_4.setMaximumSize(QSize(500, 16777215))
        self.Box_nose_4.setFont(font29)
        self.Box_nose_4.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_nose_4.setDuplicatesEnabled(True)

        self.verticalLayout_169.addWidget(self.Box_nose_4, 0, Qt.AlignmentFlag.AlignHCenter)

        self.comboBox_14 = QComboBox(self.frame_200)
        self.comboBox_14.addItem("")
        self.comboBox_14.addItem("")
        self.comboBox_14.setObjectName(u"comboBox_14")
        self.comboBox_14.setMinimumSize(QSize(500, 70))
        self.comboBox_14.setMaximumSize(QSize(500, 16777215))
        self.comboBox_14.setFont(font29)
        self.comboBox_14.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_169.addWidget(self.comboBox_14, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pushButton_38 = QPushButton(self.frame_200)
        self.pushButton_38.setObjectName(u"pushButton_38")
        self.pushButton_38.setMinimumSize(QSize(500, 70))
        self.pushButton_38.setMaximumSize(QSize(500, 16777215))
        self.pushButton_38.setFont(font29)
        self.pushButton_38.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_169.addWidget(self.pushButton_38, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pushButton_40 = QPushButton(self.frame_200)
        self.pushButton_40.setObjectName(u"pushButton_40")
        self.pushButton_40.setMinimumSize(QSize(500, 70))
        self.pushButton_40.setMaximumSize(QSize(500, 16777215))
        self.pushButton_40.setFont(font29)
        self.pushButton_40.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_169.addWidget(self.pushButton_40, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_49 = QPushButton(self.frame_200)
        self.push_backButton_49.setObjectName(u"push_backButton_49")
        self.push_backButton_49.setMinimumSize(QSize(500, 70))
        self.push_backButton_49.setFont(font29)
        self.push_backButton_49.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_169.addWidget(self.push_backButton_49, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_167.addWidget(self.frame_200)


        self.horizontalLayout_74.addWidget(self.frame_198)


        self.horizontalLayout_76.addWidget(self.frame_194)

        self.stackedWidget.addWidget(self._4_7_Buttocks)
        self._5_head = QWidget()
        self._5_head.setObjectName(u"_5_head")
        self.verticalLayout_8 = QVBoxLayout(self._5_head)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.frame_11 = QFrame(self._5_head)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setMinimumSize(QSize(0, 0))
        self.frame_11.setMaximumSize(QSize(16777215, 100))
        self.frame_11.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_17 = QVBoxLayout(self.frame_11)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")

        self.verticalLayout_8.addWidget(self.frame_11)

        self.frame_12 = QFrame(self._5_head)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setMinimumSize(QSize(0, 700))
        self.frame_12.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_12)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame_14 = QFrame(self.frame_12)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setMaximumSize(QSize(600, 16777215))
        self.frame_14.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.frame_14)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.frame_16 = QFrame(self.frame_14)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setMaximumSize(QSize(16777215, 70))
        self.frame_16.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_16.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.frame_16)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.label_6 = QLabel(self.frame_16)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font16)
        self.label_6.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_18.addWidget(self.label_6, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_16.addWidget(self.frame_16)

        self.frame_17 = QFrame(self.frame_14)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setMaximumSize(QSize(400, 16777215))
        self.frame_17.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_17.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_17)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_8 = QLabel(self.frame_17)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMaximumSize(QSize(16777215, 450))
        self.label_8.setPixmap(QPixmap(u":/images/src/images/head.png"))
        self.label_8.setScaledContents(True)

        self.horizontalLayout_10.addWidget(self.label_8, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_16.addWidget(self.frame_17, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout.addWidget(self.frame_14)

        self.frame_15 = QFrame(self.frame_12)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setMinimumSize(QSize(300, 0))
        self.frame_15.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.frame_15)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.frame_18 = QFrame(self.frame_15)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setMaximumSize(QSize(16777215, 60))
        self.frame_18.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_18.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_20 = QVBoxLayout(self.frame_18)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.label_7 = QLabel(self.frame_18)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMaximumSize(QSize(16777215, 70))
        self.label_7.setFont(font16)
        self.label_7.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_20.addWidget(self.label_7, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_19.addWidget(self.frame_18)

        self.frame_19 = QFrame(self.frame_15)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_19.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_21 = QVBoxLayout(self.frame_19)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.Box_Lob = QComboBox(self.frame_19)
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.addItem("")
        self.Box_Lob.setObjectName(u"Box_Lob")
        self.Box_Lob.setMinimumSize(QSize(600, 70))
        self.Box_Lob.setMaximumSize(QSize(600, 16777215))
        self.Box_Lob.setFont(font2)
        self.Box_Lob.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Lob.setEditable(False)
        self.Box_Lob.setCurrentText(u"")
        self.Box_Lob.setMaxVisibleItems(10)
        self.Box_Lob.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Lob.setPlaceholderText(u"                                  \u041b\u043e\u0431")

        self.verticalLayout_21.addWidget(self.Box_Lob, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_nose = QComboBox(self.frame_19)
        self.Box_nose.addItem("")
        self.Box_nose.addItem("")
        self.Box_nose.addItem("")
        self.Box_nose.addItem("")
        self.Box_nose.addItem("")
        self.Box_nose.addItem("")
        self.Box_nose.setObjectName(u"Box_nose")
        self.Box_nose.setMinimumSize(QSize(600, 70))
        self.Box_nose.setMaximumSize(QSize(600, 16777215))
        self.Box_nose.setFont(font2)
        self.Box_nose.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_nose.setDuplicatesEnabled(True)

        self.verticalLayout_21.addWidget(self.Box_nose, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_lip = QComboBox(self.frame_19)
        self.Box_lip.addItem("")
        self.Box_lip.addItem("")
        self.Box_lip.addItem("")
        self.Box_lip.addItem("")
        self.Box_lip.addItem("")
        self.Box_lip.addItem("")
        self.Box_lip.setObjectName(u"Box_lip")
        self.Box_lip.setMinimumSize(QSize(600, 70))
        self.Box_lip.setMaximumSize(QSize(600, 16777215))
        self.Box_lip.setFont(font2)
        self.Box_lip.setTabletTracking(False)
        self.Box_lip.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_lip.setEditable(False)
        self.Box_lip.setMaxCount(2147483647)

        self.verticalLayout_21.addWidget(self.Box_lip, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Chin = QComboBox(self.frame_19)
        self.Box_Chin.addItem("")
        self.Box_Chin.addItem("")
        self.Box_Chin.addItem("")
        self.Box_Chin.setObjectName(u"Box_Chin")
        self.Box_Chin.setMinimumSize(QSize(600, 70))
        self.Box_Chin.setMaximumSize(QSize(600, 16777215))
        self.Box_Chin.setFont(font2)
        self.Box_Chin.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_21.addWidget(self.Box_Chin, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_jaw = QComboBox(self.frame_19)
        self.Box_jaw.addItem("")
        self.Box_jaw.addItem("")
        self.Box_jaw.setObjectName(u"Box_jaw")
        self.Box_jaw.setMinimumSize(QSize(600, 70))
        self.Box_jaw.setMaximumSize(QSize(600, 16777215))
        self.Box_jaw.setFont(font2)
        self.Box_jaw.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_jaw.setInsertPolicy(QComboBox.InsertPolicy.InsertAtTop)

        self.verticalLayout_21.addWidget(self.Box_jaw, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_ear = QComboBox(self.frame_19)
        self.Box_ear.addItem("")
        self.Box_ear.addItem("")
        self.Box_ear.setObjectName(u"Box_ear")
        self.Box_ear.setMinimumSize(QSize(600, 70))
        self.Box_ear.setMaximumSize(QSize(600, 16777215))
        self.Box_ear.setFont(font2)
        self.Box_ear.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_21.addWidget(self.Box_ear, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Back_head = QComboBox(self.frame_19)
        self.Box_Back_head.addItem("")
        self.Box_Back_head.addItem("")
        self.Box_Back_head.addItem("")
        self.Box_Back_head.setObjectName(u"Box_Back_head")
        self.Box_Back_head.setMinimumSize(QSize(600, 70))
        self.Box_Back_head.setMaximumSize(QSize(600, 16777215))
        self.Box_Back_head.setFont(font2)
        self.Box_Back_head.setMouseTracking(True)
        self.Box_Back_head.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_21.addWidget(self.Box_Back_head, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_top_head = QPushButton(self.frame_19)
        self.Button_top_head.setObjectName(u"Button_top_head")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.Button_top_head.sizePolicy().hasHeightForWidth())
        self.Button_top_head.setSizePolicy(sizePolicy2)
        self.Button_top_head.setMinimumSize(QSize(600, 70))
        self.Button_top_head.setMaximumSize(QSize(620, 16777215))
        self.Button_top_head.setFont(font2)
        self.Button_top_head.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_21.addWidget(self.Button_top_head, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_19.addWidget(self.frame_19)


        self.horizontalLayout.addWidget(self.frame_15)


        self.verticalLayout_8.addWidget(self.frame_12)

        self.frame_118 = QFrame(self._5_head)
        self.frame_118.setObjectName(u"frame_118")
        self.frame_118.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_118.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_106 = QVBoxLayout(self.frame_118)
        self.verticalLayout_106.setObjectName(u"verticalLayout_106")
        self.push_backButton_4 = QPushButton(self.frame_118)
        self.push_backButton_4.setObjectName(u"push_backButton_4")
        sizePolicy1.setHeightForWidth(self.push_backButton_4.sizePolicy().hasHeightForWidth())
        self.push_backButton_4.setSizePolicy(sizePolicy1)
        self.push_backButton_4.setMinimumSize(QSize(250, 70))
        self.push_backButton_4.setMaximumSize(QSize(500, 150))
        self.push_backButton_4.setSizeIncrement(QSize(1000, 0))
        self.push_backButton_4.setBaseSize(QSize(300, 0))
        self.push_backButton_4.setFont(font6)
        self.push_backButton_4.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_106.addWidget(self.push_backButton_4, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_8.addWidget(self.frame_118, 0, Qt.AlignmentFlag.AlignVCenter)

        self.stackedWidget.addWidget(self._5_head)
        self._4_2_chest = QWidget()
        self._4_2_chest.setObjectName(u"_4_2_chest")
        self.horizontalLayout_61 = QHBoxLayout(self._4_2_chest)
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.frame_159 = QFrame(self._4_2_chest)
        self.frame_159.setObjectName(u"frame_159")
        self.frame_159.setMinimumSize(QSize(0, 700))
        self.frame_159.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_159.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_59 = QHBoxLayout(self.frame_159)
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.frame_160 = QFrame(self.frame_159)
        self.frame_160.setObjectName(u"frame_160")
        self.frame_160.setMaximumSize(QSize(600, 16777215))
        self.frame_160.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_160.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_140 = QVBoxLayout(self.frame_160)
        self.verticalLayout_140.setObjectName(u"verticalLayout_140")
        self.frame_161 = QFrame(self.frame_160)
        self.frame_161.setObjectName(u"frame_161")
        self.frame_161.setMaximumSize(QSize(16777215, 70))
        self.frame_161.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_161.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_141 = QVBoxLayout(self.frame_161)
        self.verticalLayout_141.setObjectName(u"verticalLayout_141")
        self.label_80 = QLabel(self.frame_161)
        self.label_80.setObjectName(u"label_80")
        self.label_80.setFont(font16)
        self.label_80.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_141.addWidget(self.label_80, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_140.addWidget(self.frame_161)

        self.frame_162 = QFrame(self.frame_160)
        self.frame_162.setObjectName(u"frame_162")
        self.frame_162.setMaximumSize(QSize(400, 16777215))
        self.frame_162.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_162.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_60 = QHBoxLayout(self.frame_162)
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.label_81 = QLabel(self.frame_162)
        self.label_81.setObjectName(u"label_81")
        self.label_81.setMaximumSize(QSize(16777215, 450))
        self.label_81.setPixmap(QPixmap(u":/images/src/images/torso.png"))
        self.label_81.setScaledContents(True)

        self.horizontalLayout_60.addWidget(self.label_81, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_140.addWidget(self.frame_162, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_59.addWidget(self.frame_160)

        self.frame_163 = QFrame(self.frame_159)
        self.frame_163.setObjectName(u"frame_163")
        self.frame_163.setMinimumSize(QSize(300, 0))
        self.frame_163.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_163.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_142 = QVBoxLayout(self.frame_163)
        self.verticalLayout_142.setObjectName(u"verticalLayout_142")
        self.frame_164 = QFrame(self.frame_163)
        self.frame_164.setObjectName(u"frame_164")
        self.frame_164.setMaximumSize(QSize(16777215, 60))
        self.frame_164.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_164.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_143 = QVBoxLayout(self.frame_164)
        self.verticalLayout_143.setObjectName(u"verticalLayout_143")
        self.label_82 = QLabel(self.frame_164)
        self.label_82.setObjectName(u"label_82")
        self.label_82.setMaximumSize(QSize(16777215, 70))
        self.label_82.setFont(font16)
        self.label_82.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_143.addWidget(self.label_82, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_142.addWidget(self.frame_164)

        self.frame_165 = QFrame(self.frame_163)
        self.frame_165.setObjectName(u"frame_165")
        self.frame_165.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_165.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_144 = QVBoxLayout(self.frame_165)
        self.verticalLayout_144.setObjectName(u"verticalLayout_144")
        self.Button_anterior = QPushButton(self.frame_165)
        self.Button_anterior.setObjectName(u"Button_anterior")
        self.Button_anterior.setMinimumSize(QSize(700, 70))
        self.Button_anterior.setMaximumSize(QSize(600, 16777215))
        self.Button_anterior.setFont(font10)
        self.Button_anterior.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_144.addWidget(self.Button_anterior, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Thoracic = QComboBox(self.frame_165)
        self.Box_Thoracic.addItem("")
        self.Box_Thoracic.addItem("")
        self.Box_Thoracic.setObjectName(u"Box_Thoracic")
        self.Box_Thoracic.setMinimumSize(QSize(700, 70))
        self.Box_Thoracic.setMaximumSize(QSize(600, 16777215))
        self.Box_Thoracic.setFont(font10)
        self.Box_Thoracic.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Thoracic.setEditable(False)
        self.Box_Thoracic.setCurrentText(u"")
        self.Box_Thoracic.setMaxVisibleItems(10)
        self.Box_Thoracic.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Thoracic.setPlaceholderText(u"                                      \u0413\u0440\u0443\u0434\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c")

        self.verticalLayout_144.addWidget(self.Box_Thoracic, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Quadrant = QComboBox(self.frame_165)
        self.Box_Quadrant.addItem("")
        self.Box_Quadrant.addItem("")
        self.Box_Quadrant.addItem("")
        self.Box_Quadrant.addItem("")
        self.Box_Quadrant.setObjectName(u"Box_Quadrant")
        self.Box_Quadrant.setMinimumSize(QSize(700, 70))
        self.Box_Quadrant.setMaximumSize(QSize(600, 16777215))
        self.Box_Quadrant.setFont(font10)
        self.Box_Quadrant.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_144.addWidget(self.Box_Quadrant, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_breast = QComboBox(self.frame_165)
        self.Box_breast.addItem("")
        self.Box_breast.addItem("")
        self.Box_breast.addItem("")
        self.Box_breast.addItem("")
        self.Box_breast.addItem("")
        self.Box_breast.addItem("")
        self.Box_breast.setObjectName(u"Box_breast")
        self.Box_breast.setMinimumSize(QSize(700, 70))
        self.Box_breast.setMaximumSize(QSize(600, 16777215))
        self.Box_breast.setFont(font10)
        self.Box_breast.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_144.addWidget(self.Box_breast, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Scapular = QComboBox(self.frame_165)
        self.Box_Scapular.addItem("")
        self.Box_Scapular.addItem("")
        self.Box_Scapular.setObjectName(u"Box_Scapular")
        self.Box_Scapular.setMinimumSize(QSize(700, 70))
        self.Box_Scapular.setMaximumSize(QSize(600, 16777215))
        self.Box_Scapular.setFont(font10)
        self.Box_Scapular.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")

        self.verticalLayout_144.addWidget(self.Box_Scapular, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_Posterior = QPushButton(self.frame_165)
        self.Button_Posterior.setObjectName(u"Button_Posterior")
        self.Button_Posterior.setMinimumSize(QSize(700, 70))
        self.Button_Posterior.setMaximumSize(QSize(600, 16777215))
        self.Button_Posterior.setFont(font10)
        self.Button_Posterior.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_144.addWidget(self.Button_Posterior, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_39 = QPushButton(self.frame_165)
        self.push_backButton_39.setObjectName(u"push_backButton_39")
        self.push_backButton_39.setMinimumSize(QSize(700, 70))
        self.push_backButton_39.setFont(font10)
        self.push_backButton_39.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_144.addWidget(self.push_backButton_39, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_142.addWidget(self.frame_165)


        self.horizontalLayout_59.addWidget(self.frame_163)


        self.horizontalLayout_61.addWidget(self.frame_159)

        self.stackedWidget.addWidget(self._4_2_chest)
        self._7_result = QWidget()
        self._7_result.setObjectName(u"_7_result")
        self.horizontalLayout_15 = QHBoxLayout(self._7_result)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.frame_29 = QFrame(self._7_result)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setMinimumSize(QSize(600, 0))
        self.frame_29.setMaximumSize(QSize(450, 16777215))
        self.frame_29.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_29.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_32 = QVBoxLayout(self.frame_29)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.frame_35 = QFrame(self.frame_29)
        self.frame_35.setObjectName(u"frame_35")
        self.frame_35.setMinimumSize(QSize(400, 0))
        self.frame_35.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_35.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_22 = QVBoxLayout(self.frame_35)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.label_15 = QLabel(self.frame_35)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setEnabled(True)
        self.label_15.setMinimumSize(QSize(0, 0))
        self.label_15.setMaximumSize(QSize(16777215, 80))
        font30 = QFont()
        font30.setFamilies([u"DejaVu Sans"])
        font30.setPointSize(22)
        font30.setBold(True)
        font30.setUnderline(False)
        font30.setStrikeOut(False)
        font30.setKerning(True)
        font30.setStyleStrategy(QFont.PreferDefault)
        font30.setHintingPreference(QFont.PreferDefaultHinting)
        self.label_15.setFont(font30)
        self.label_15.setAutoFillBackground(False)
        self.label_15.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")
        self.label_15.setTextFormat(Qt.TextFormat.AutoText)
        self.label_15.setScaledContents(False)
        self.label_15.setWordWrap(True)
        self.label_15.setIndent(0)
        self.label_15.setOpenExternalLinks(False)

        self.verticalLayout_22.addWidget(self.label_15)

        self.label_name = QLabel(self.frame_35)
        self.label_name.setObjectName(u"label_name")
        self.label_name.setFont(font12)
        self.label_name.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_22.addWidget(self.label_name)

        self.line = QFrame(self.frame_35)
        self.line.setObjectName(u"line")
        self.line.setMinimumSize(QSize(0, 2))
        self.line.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0.761364, stop:0 rgba(189, 189, 189, 255), stop:1 rgba(118, 118, 118, 255));\n"
"border-radius: 10px;\n"
"")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_22.addWidget(self.line)

        self.label_3name = QLabel(self.frame_35)
        self.label_3name.setObjectName(u"label_3name")
        font31 = QFont()
        font31.setFamilies([u"DejaVu Sans"])
        font31.setPointSize(20)
        font31.setBold(True)
        self.label_3name.setFont(font31)
        self.label_3name.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_22.addWidget(self.label_3name)

        self.label_2name = QLabel(self.frame_35)
        self.label_2name.setObjectName(u"label_2name")
        self.label_2name.setFont(font12)
        self.label_2name.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_22.addWidget(self.label_2name)

        self.frame_130 = QFrame(self.frame_35)
        self.frame_130.setObjectName(u"frame_130")
        self.frame_130.setMaximumSize(QSize(16777215, 120))
        self.frame_130.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_130.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_102 = QVBoxLayout(self.frame_130)
        self.verticalLayout_102.setObjectName(u"verticalLayout_102")
        self.push_backButton_12 = QPushButton(self.frame_130)
        self.push_backButton_12.setObjectName(u"push_backButton_12")
        self.push_backButton_12.setMinimumSize(QSize(330, 80))
        font32 = QFont()
        font32.setFamilies([u"DejaVu Sans"])
        font32.setPointSize(23)
        self.push_backButton_12.setFont(font32)
        self.push_backButton_12.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_102.addWidget(self.push_backButton_12)


        self.verticalLayout_22.addWidget(self.frame_130, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_32.addWidget(self.frame_35)


        self.horizontalLayout_15.addWidget(self.frame_29)

        self.frame_30 = QFrame(self._7_result)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_30.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_29 = QVBoxLayout(self.frame_30)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.frame_31 = QFrame(self.frame_30)
        self.frame_31.setObjectName(u"frame_31")
        self.frame_31.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_31.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_30 = QVBoxLayout(self.frame_31)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.frame_33 = QFrame(self.frame_31)
        self.frame_33.setObjectName(u"frame_33")
        self.frame_33.setMinimumSize(QSize(21, 93))
        self.frame_33.setMaximumSize(QSize(16777215, 100))
        self.frame_33.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_33.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_34 = QVBoxLayout(self.frame_33)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.label_16 = QLabel(self.frame_33)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font16)
        self.label_16.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_34.addWidget(self.label_16, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_30.addWidget(self.frame_33)

        self.frame_34 = QFrame(self.frame_31)
        self.frame_34.setObjectName(u"frame_34")
        self.frame_34.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_34.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_33 = QVBoxLayout(self.frame_34)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.label_17 = QLabel(self.frame_34)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(700, 600))
        self.label_17.setMaximumSize(QSize(700, 600))
        self.label_17.setSizeIncrement(QSize(0, 0))
        self.label_17.setScaledContents(True)

        self.verticalLayout_33.addWidget(self.label_17, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_30.addWidget(self.frame_34)


        self.verticalLayout_29.addWidget(self.frame_31, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_32 = QFrame(self.frame_30)
        self.frame_32.setObjectName(u"frame_32")
        self.frame_32.setMinimumSize(QSize(0, 100))
        self.frame_32.setMaximumSize(QSize(16777215, 150))
        self.frame_32.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_32.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.frame_32)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.pushButton_16 = QPushButton(self.frame_32)
        self.pushButton_16.setObjectName(u"pushButton_16")
        self.pushButton_16.setMinimumSize(QSize(330, 80))
        font33 = QFont()
        font33.setFamilies([u"DejaVu Sans"])
        font33.setPointSize(23)
        font33.setWeight(QFont.Medium)
        font33.setItalic(False)
        font33.setUnderline(False)
        font33.setStrikeOut(False)
        font33.setKerning(False)
        self.pushButton_16.setFont(font33)
        self.pushButton_16.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_16.addWidget(self.pushButton_16, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pushButton_17 = QPushButton(self.frame_32)
        self.pushButton_17.setObjectName(u"pushButton_17")
        self.pushButton_17.setMinimumSize(QSize(330, 80))
        font34 = QFont()
        font34.setFamilies([u"DejaVu Sans"])
        font34.setPointSize(23)
        font34.setWeight(QFont.Medium)
        font34.setKerning(False)
        self.pushButton_17.setFont(font34)
        self.pushButton_17.setStyleSheet(u"QPushButton{\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	background-color: rgb(187, 174, 0);\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_16.addWidget(self.pushButton_17, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_29.addWidget(self.frame_32)


        self.horizontalLayout_15.addWidget(self.frame_30, 0, Qt.AlignmentFlag.AlignHCenter)

        self.stackedWidget.addWidget(self._7_result)
        self._8_completion = QWidget()
        self._8_completion.setObjectName(u"_8_completion")
        self.horizontalLayout_18 = QHBoxLayout(self._8_completion)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.frame_37 = QFrame(self._8_completion)
        self.frame_37.setObjectName(u"frame_37")
        self.frame_37.setMinimumSize(QSize(500, 0))
        self.frame_37.setMaximumSize(QSize(300, 16777215))
        self.frame_37.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_37.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_35 = QVBoxLayout(self.frame_37)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.frame_39 = QFrame(self.frame_37)
        self.frame_39.setObjectName(u"frame_39")
        self.frame_39.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_39.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_37 = QVBoxLayout(self.frame_39)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.label_5 = QLabel(self.frame_39)
        self.label_5.setObjectName(u"label_5")
        font35 = QFont()
        font35.setFamilies([u"DejaVu Sans"])
        font35.setPointSize(28)
        font35.setBold(True)
        self.label_5.setFont(font35)
        self.label_5.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"background-color: rgba(191, 64, 64, 0);")

        self.verticalLayout_37.addWidget(self.label_5)

        self.label_name2 = QLabel(self.frame_39)
        self.label_name2.setObjectName(u"label_name2")
        self.label_name2.setMinimumSize(QSize(0, 150))
        font36 = QFont()
        font36.setFamilies([u"DejaVu Sans"])
        font36.setPointSize(19)
        self.label_name2.setFont(font36)
        self.label_name2.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_37.addWidget(self.label_name2)

        self.line_2 = QFrame(self.frame_39)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0.761364, stop:0 rgba(189, 189, 189, 255), stop:1 rgba(118, 118, 118, 255));\n"
"border-radius: 10px;\n"
"")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_37.addWidget(self.line_2)

        self.label_18 = QLabel(self.frame_39)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font31)

        self.verticalLayout_37.addWidget(self.label_18)

        self.label_3name2 = QLabel(self.frame_39)
        self.label_3name2.setObjectName(u"label_3name2")
        font37 = QFont()
        font37.setFamilies([u"DejaVu Sans"])
        font37.setPointSize(17)
        self.label_3name2.setFont(font37)
        self.label_3name2.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_37.addWidget(self.label_3name2)

        self.label_oblast2 = QLabel(self.frame_39)
        self.label_oblast2.setObjectName(u"label_oblast2")
        self.label_oblast2.setFont(font37)
        self.label_oblast2.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_37.addWidget(self.label_oblast2)

        self.label_10 = QLabel(self.frame_39)
        self.label_10.setObjectName(u"label_10")
        font38 = QFont()
        font38.setFamilies([u"DejaVu Sans"])
        font38.setPointSize(17)
        font38.setBold(False)
        self.label_10.setFont(font38)
        self.label_10.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_37.addWidget(self.label_10)


        self.verticalLayout_35.addWidget(self.frame_39)

        self.frame_40 = QFrame(self.frame_37)
        self.frame_40.setObjectName(u"frame_40")
        self.frame_40.setMinimumSize(QSize(0, 0))
        self.frame_40.setMaximumSize(QSize(16777215, 350))
        self.frame_40.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_40.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_42 = QVBoxLayout(self.frame_40)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.Button_Analysis_ii = QPushButton(self.frame_40)
        self.Button_Analysis_ii.setObjectName(u"Button_Analysis_ii")
        self.Button_Analysis_ii.setMinimumSize(QSize(0, 70))
        font39 = QFont()
        font39.setFamilies([u"DejaVu Sans"])
        font39.setPointSize(30)
        font39.setWeight(QFont.Medium)
        self.Button_Analysis_ii.setFont(font39)
        self.Button_Analysis_ii.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:1, y1:1, x2:0.0158998, y2:0, stop:0 rgba(89, 0, 219, 255), stop:1 rgba(222, 188, 255, 255));\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid black;\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"border: 1.5px solid black;\n"
"border-color: 1.5px white;")

        self.verticalLayout_42.addWidget(self.Button_Analysis_ii)

        self.pushButton_21 = QPushButton(self.frame_40)
        self.pushButton_21.setObjectName(u"pushButton_21")
        self.pushButton_21.setMinimumSize(QSize(0, 70))
        font40 = QFont()
        font40.setFamilies([u"DejaVu Sans"])
        font40.setPointSize(27)
        font40.setWeight(QFont.Medium)
        self.pushButton_21.setFont(font40)
        self.pushButton_21.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_42.addWidget(self.pushButton_21)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_42.addItem(self.verticalSpacer)

        self.push_backButton_17 = QPushButton(self.frame_40)
        self.push_backButton_17.setObjectName(u"push_backButton_17")
        self.push_backButton_17.setMinimumSize(QSize(0, 70))
        self.push_backButton_17.setFont(font13)
        self.push_backButton_17.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_42.addWidget(self.push_backButton_17)


        self.verticalLayout_35.addWidget(self.frame_40)


        self.horizontalLayout_18.addWidget(self.frame_37)

        self.frame_38 = QFrame(self._8_completion)
        self.frame_38.setObjectName(u"frame_38")
        self.frame_38.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_38.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_36 = QVBoxLayout(self.frame_38)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.frame_41 = QFrame(self.frame_38)
        self.frame_41.setObjectName(u"frame_41")
        self.frame_41.setMinimumSize(QSize(0, 200))
        self.frame_41.setMaximumSize(QSize(16777215, 200))
        self.frame_41.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_41.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.frame_41)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.label_20 = QLabel(self.frame_41)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setFont(font16)
        self.label_20.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_39.addWidget(self.label_20, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_36.addWidget(self.frame_41)

        self.frame_42 = QFrame(self.frame_38)
        self.frame_42.setObjectName(u"frame_42")
        self.frame_42.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_42.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_38 = QVBoxLayout(self.frame_42)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.label_19 = QLabel(self.frame_42)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setMinimumSize(QSize(700, 600))
        self.label_19.setMaximumSize(QSize(700, 600))
        self.label_19.setPixmap(QPixmap(u"src/images/unnamed.jpg"))
        self.label_19.setScaledContents(True)

        self.verticalLayout_38.addWidget(self.label_19, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_36.addWidget(self.frame_42)


        self.horizontalLayout_18.addWidget(self.frame_38)

        self.stackedWidget.addWidget(self._8_completion)
        self._4_1_neck = QWidget()
        self._4_1_neck.setObjectName(u"_4_1_neck")
        self.horizontalLayout_58 = QHBoxLayout(self._4_1_neck)
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.frame_152 = QFrame(self._4_1_neck)
        self.frame_152.setObjectName(u"frame_152")
        self.frame_152.setMinimumSize(QSize(0, 700))
        self.frame_152.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_152.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_56 = QHBoxLayout(self.frame_152)
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.frame_153 = QFrame(self.frame_152)
        self.frame_153.setObjectName(u"frame_153")
        self.frame_153.setMaximumSize(QSize(600, 16777215))
        self.frame_153.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_153.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_135 = QVBoxLayout(self.frame_153)
        self.verticalLayout_135.setObjectName(u"verticalLayout_135")
        self.frame_154 = QFrame(self.frame_153)
        self.frame_154.setObjectName(u"frame_154")
        self.frame_154.setMaximumSize(QSize(16777215, 70))
        self.frame_154.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_154.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_136 = QVBoxLayout(self.frame_154)
        self.verticalLayout_136.setObjectName(u"verticalLayout_136")
        self.label_77 = QLabel(self.frame_154)
        self.label_77.setObjectName(u"label_77")
        self.label_77.setFont(font16)
        self.label_77.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_136.addWidget(self.label_77, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_135.addWidget(self.frame_154)

        self.frame_155 = QFrame(self.frame_153)
        self.frame_155.setObjectName(u"frame_155")
        self.frame_155.setMaximumSize(QSize(400, 16777215))
        self.frame_155.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_155.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_57 = QHBoxLayout(self.frame_155)
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.label_78 = QLabel(self.frame_155)
        self.label_78.setObjectName(u"label_78")
        self.label_78.setMaximumSize(QSize(16777215, 450))
        self.label_78.setPixmap(QPixmap(u":/images/src/images/head.png"))
        self.label_78.setScaledContents(True)

        self.horizontalLayout_57.addWidget(self.label_78, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_135.addWidget(self.frame_155, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_56.addWidget(self.frame_153)

        self.frame_156 = QFrame(self.frame_152)
        self.frame_156.setObjectName(u"frame_156")
        self.frame_156.setMinimumSize(QSize(300, 0))
        self.frame_156.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_156.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_137 = QVBoxLayout(self.frame_156)
        self.verticalLayout_137.setObjectName(u"verticalLayout_137")
        self.frame_157 = QFrame(self.frame_156)
        self.frame_157.setObjectName(u"frame_157")
        self.frame_157.setMaximumSize(QSize(16777215, 60))
        self.frame_157.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_157.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_138 = QVBoxLayout(self.frame_157)
        self.verticalLayout_138.setObjectName(u"verticalLayout_138")
        self.label_79 = QLabel(self.frame_157)
        self.label_79.setObjectName(u"label_79")
        self.label_79.setMaximumSize(QSize(16777215, 70))
        self.label_79.setFont(font16)
        self.label_79.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_138.addWidget(self.label_79, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_137.addWidget(self.frame_157)

        self.frame_158 = QFrame(self.frame_156)
        self.frame_158.setObjectName(u"frame_158")
        self.frame_158.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_158.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_139 = QVBoxLayout(self.frame_158)
        self.verticalLayout_139.setObjectName(u"verticalLayout_139")
        self.Button_chin = QPushButton(self.frame_158)
        self.Button_chin.setObjectName(u"Button_chin")
        self.Button_chin.setMinimumSize(QSize(600, 70))
        self.Button_chin.setMaximumSize(QSize(500, 16777215))
        self.Button_chin.setFont(font29)
        self.Button_chin.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_139.addWidget(self.Button_chin, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Submandibular = QComboBox(self.frame_158)
        self.Box_Submandibular.addItem("")
        self.Box_Submandibular.addItem("")
        self.Box_Submandibular.setObjectName(u"Box_Submandibular")
        self.Box_Submandibular.setMinimumSize(QSize(600, 70))
        self.Box_Submandibular.setMaximumSize(QSize(500, 16777215))
        self.Box_Submandibular.setFont(font29)
        self.Box_Submandibular.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 	width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     	height: 30px;\n"
"}\n"
"\n"
"QComboBox::down-arrow:on { /* shift the arrow when popup is open */\n"
"    top: 20px;\n"
"    left: 20px;\n"
"}\n"
"\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,"
                        " stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"}\n"
"\n"
"    \n"
"\n"
"\n"
"")
        self.Box_Submandibular.setEditable(False)
        self.Box_Submandibular.setCurrentText(u"")
        self.Box_Submandibular.setMaxVisibleItems(10)
        self.Box_Submandibular.setInsertPolicy(QComboBox.InsertPolicy.InsertAfterCurrent)
        self.Box_Submandibular.setPlaceholderText(u"                  \u041f\u043e\u0434\u0447\u0435\u043b\u044e\u0441\u0442\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c")

        self.verticalLayout_139.addWidget(self.Box_Submandibular, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Button_region_neck = QPushButton(self.frame_158)
        self.Button_region_neck.setObjectName(u"Button_region_neck")
        self.Button_region_neck.setMinimumSize(QSize(600, 70))
        self.Button_region_neck.setMaximumSize(QSize(600, 16777215))
        self.Button_region_neck.setFont(font29)
        self.Button_region_neck.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.verticalLayout_139.addWidget(self.Button_region_neck, 0, Qt.AlignmentFlag.AlignHCenter)

        self.Box_Anterolateral = QComboBox(self.frame_158)
        self.Box_Anterolateral.addItem("")
        self.Box_Anterolateral.addItem("")
        self.Box_Anterolateral.addItem("")
        self.Box_Anterolateral.addItem("")
        self.Box_Anterolateral.addItem("")
        self.Box_Anterolateral.setObjectName(u"Box_Anterolateral")
        self.Box_Anterolateral.setMinimumSize(QSize(600, 70))
        self.Box_Anterolateral.setMaximumSize(QSize(500, 16777215))
        self.Box_Anterolateral.setFont(font29)
        self.Box_Anterolateral.setStyleSheet(u"QComboBox {\n"
"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"color: rgb(255, 255, 255);\n"
"border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    width:80px;\n"
"    border-left-style: solid; /* just a single line */\n"
"    border-top-right-radius: 8px; /* same radius as the QComboBox */\n"
"    border-bottom-right-radius: 3px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(/home/user/QT_Progects/untitled/src/images/down.png);\n"
"	 width: 30px;  /* \u0428\u0438\u0440\u0438\u043d\u0430 \u0441\u0442\u0440\u0435\u043b\u043a\u0438 */\n"
"     height: 30px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 rgba(0, 15, 135, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.Box_Anterolateral.setDuplicatesEnabled(True)

        self.verticalLayout_139.addWidget(self.Box_Anterolateral, 0, Qt.AlignmentFlag.AlignHCenter)

        self.push_backButton_36 = QPushButton(self.frame_158)
        self.push_backButton_36.setObjectName(u"push_backButton_36")
        self.push_backButton_36.setMinimumSize(QSize(600, 70))
        self.push_backButton_36.setMaximumSize(QSize(500, 16777215))
        self.push_backButton_36.setFont(font29)
        self.push_backButton_36.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_139.addWidget(self.push_backButton_36, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_137.addWidget(self.frame_158)


        self.horizontalLayout_56.addWidget(self.frame_156)


        self.horizontalLayout_58.addWidget(self.frame_152)

        self.stackedWidget.addWidget(self._4_1_neck)
        self._9_3_AB = QWidget()
        self._9_3_AB.setObjectName(u"_9_3_AB")
        self.verticalLayout_28 = QVBoxLayout(self._9_3_AB)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.frame_25 = QFrame(self._9_3_AB)
        self.frame_25.setObjectName(u"frame_25")
        self.frame_25.setMaximumSize(QSize(16777215, 70))
        self.frame_25.setStyleSheet(u"background-color:rgb(249, 240, 107);\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_25.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_25.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_31 = QVBoxLayout(self.frame_25)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.label_12 = QLabel(self.frame_25)
        self.label_12.setObjectName(u"label_12")
        font41 = QFont()
        font41.setFamilies([u"DejaVu Sans"])
        font41.setPointSize(36)
        self.label_12.setFont(font41)
        self.label_12.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_31.addWidget(self.label_12, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_28.addWidget(self.frame_25)

        self.frame_26 = QFrame(self._9_3_AB)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setStyleSheet(u"background-color: rgb(153, 193, 241);\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_26.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_26.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_110 = QVBoxLayout(self.frame_26)
        self.verticalLayout_110.setObjectName(u"verticalLayout_110")
        self.frame_119 = QFrame(self.frame_26)
        self.frame_119.setObjectName(u"frame_119")
        self.frame_119.setStyleSheet(u"background-color: rgb(143, 240, 164);\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_119.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_119.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.frame_119)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.frame_126 = QFrame(self.frame_119)
        self.frame_126.setObjectName(u"frame_126")
        self.frame_126.setMaximumSize(QSize(600, 16777215))
        self.frame_126.setStyleSheet(u"background-color: rgb(249, 240, 107);\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_126.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_126.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_115 = QVBoxLayout(self.frame_126)
        self.verticalLayout_115.setObjectName(u"verticalLayout_115")
        self.frame_28 = QFrame(self.frame_126)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setMinimumSize(QSize(0, 387))
        self.frame_28.setMaximumSize(QSize(16777215, 16777215))
        self.frame_28.setStyleSheet(u"background-color: rgb(143, 240, 164);\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_28.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_28.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_51 = QHBoxLayout(self.frame_28)
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.label_67 = QLabel(self.frame_28)
        self.label_67.setObjectName(u"label_67")
        self.label_67.setMinimumSize(QSize(0, 100))
        self.label_67.setPixmap(QPixmap(u"src/images/unnamed.jpg"))

        self.horizontalLayout_51.addWidget(self.label_67, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_115.addWidget(self.frame_28, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_13.addWidget(self.frame_126)

        self.frame_127 = QFrame(self.frame_119)
        self.frame_127.setObjectName(u"frame_127")
        self.frame_127.setMaximumSize(QSize(600, 16777215))
        self.frame_127.setStyleSheet(u"background-color: rgb(249, 240, 107);\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_127.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_127.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_117 = QVBoxLayout(self.frame_127)
        self.verticalLayout_117.setObjectName(u"verticalLayout_117")
        self.label_61 = QLabel(self.frame_127)
        self.label_61.setObjectName(u"label_61")
        self.label_61.setMaximumSize(QSize(16777215, 80))
        self.label_61.setFont(font2)
        self.label_61.setStyleSheet(u"QLabel {\n"
"    padding: 20px;               /* \u0412\u043d\u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0435 \u043e\u0442\u0441\u0442\u0443\u043f\u044b */\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")

        self.verticalLayout_117.addWidget(self.label_61)

        self.label_62 = QLabel(self.frame_127)
        self.label_62.setObjectName(u"label_62")
        self.label_62.setMaximumSize(QSize(16777215, 80))
        self.label_62.setFont(font2)
        self.label_62.setStyleSheet(u"QLabel {\n"
"    padding: 20px;               /* \u0412\u043d\u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0435 \u043e\u0442\u0441\u0442\u0443\u043f\u044b */\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")

        self.verticalLayout_117.addWidget(self.label_62)

        self.label_63 = QLabel(self.frame_127)
        self.label_63.setObjectName(u"label_63")
        self.label_63.setMaximumSize(QSize(16777215, 80))
        self.label_63.setFont(font2)
        self.label_63.setStyleSheet(u"QLabel {\n"
"    padding: 20px;               /* \u0412\u043d\u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0435 \u043e\u0442\u0441\u0442\u0443\u043f\u044b */\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")

        self.verticalLayout_117.addWidget(self.label_63)

        self.label_64 = QLabel(self.frame_127)
        self.label_64.setObjectName(u"label_64")
        self.label_64.setMaximumSize(QSize(16777215, 80))
        self.label_64.setFont(font2)
        self.label_64.setStyleSheet(u"QLabel {\n"
"    padding: 20px;               /* \u0412\u043d\u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0435 \u043e\u0442\u0441\u0442\u0443\u043f\u044b */\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")

        self.verticalLayout_117.addWidget(self.label_64)

        self.label_66 = QLabel(self.frame_127)
        self.label_66.setObjectName(u"label_66")
        self.label_66.setMaximumSize(QSize(16777215, 80))
        self.label_66.setFont(font2)
        self.label_66.setStyleSheet(u"QLabel {\n"
"    padding: 20px;               /* \u0412\u043d\u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0435 \u043e\u0442\u0441\u0442\u0443\u043f\u044b */\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")

        self.verticalLayout_117.addWidget(self.label_66)

        self.label_68 = QLabel(self.frame_127)
        self.label_68.setObjectName(u"label_68")
        self.label_68.setMaximumSize(QSize(16777215, 80))
        self.label_68.setFont(font2)
        self.label_68.setStyleSheet(u"QLabel {\n"
"    padding: 20px;               /* \u0412\u043d\u0443\u0442\u0440\u0435\u043d\u043d\u0438\u0435 \u043e\u0442\u0441\u0442\u0443\u043f\u044b */\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 40px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}")

        self.verticalLayout_117.addWidget(self.label_68)


        self.horizontalLayout_13.addWidget(self.frame_127)


        self.verticalLayout_110.addWidget(self.frame_119)


        self.verticalLayout_28.addWidget(self.frame_26)

        self.frame_27 = QFrame(self._9_3_AB)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setMinimumSize(QSize(0, 100))
        self.frame_27.setMaximumSize(QSize(16777215, 100))
        self.frame_27.setStyleSheet(u"\n"
"background-color: rgb(249, 240, 107);;\n"
"background-color: rgba(30, 70, 91, 0);")
        self.frame_27.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_27.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_46 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.push_backButton_9 = QPushButton(self.frame_27)
        self.push_backButton_9.setObjectName(u"push_backButton_9")
        sizePolicy1.setHeightForWidth(self.push_backButton_9.sizePolicy().hasHeightForWidth())
        self.push_backButton_9.setSizePolicy(sizePolicy1)
        self.push_backButton_9.setMinimumSize(QSize(450, 70))
        self.push_backButton_9.setMaximumSize(QSize(550, 100))
        self.push_backButton_9.setFont(font26)
        self.push_backButton_9.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_46.addWidget(self.push_backButton_9)

        self.pushButton_10 = QPushButton(self.frame_27)
        self.pushButton_10.setObjectName(u"pushButton_10")
        sizePolicy1.setHeightForWidth(self.pushButton_10.sizePolicy().hasHeightForWidth())
        self.pushButton_10.setSizePolicy(sizePolicy1)
        self.pushButton_10.setMinimumSize(QSize(450, 70))
        self.pushButton_10.setMaximumSize(QSize(550, 100))
        self.pushButton_10.setFont(font26)
        self.pushButton_10.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_46.addWidget(self.pushButton_10)


        self.verticalLayout_28.addWidget(self.frame_27)

        self.stackedWidget.addWidget(self._9_3_AB)
        self.sings_mel = QWidget()
        self.sings_mel.setObjectName(u"sings_mel")
        self.verticalLayout_23 = QVBoxLayout(self.sings_mel)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.frame_20 = QFrame(self.sings_mel)
        self.frame_20.setObjectName(u"frame_20")
        self.frame_20.setMaximumSize(QSize(16777215, 60))
        self.frame_20.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_20.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_20.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_109 = QVBoxLayout(self.frame_20)
        self.verticalLayout_109.setObjectName(u"verticalLayout_109")
        self.label_65 = QLabel(self.frame_20)
        self.label_65.setObjectName(u"label_65")
        self.label_65.setFont(font32)
        self.label_65.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_109.addWidget(self.label_65, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_23.addWidget(self.frame_20)

        self.frame_21 = QFrame(self.sings_mel)
        self.frame_21.setObjectName(u"frame_21")
        self.frame_21.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_21.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_21.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.frame_21)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.frame_122 = QFrame(self.frame_21)
        self.frame_122.setObjectName(u"frame_122")
        self.frame_122.setMinimumSize(QSize(550, 0))
        self.frame_122.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_122.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_122.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_111 = QVBoxLayout(self.frame_122)
        self.verticalLayout_111.setObjectName(u"verticalLayout_111")
        self.Box_Prm_2 = QCheckBox(self.frame_122)
        self.Box_Prm_2.setObjectName(u"Box_Prm_2")
        sizePolicy1.setHeightForWidth(self.Box_Prm_2.sizePolicy().hasHeightForWidth())
        self.Box_Prm_2.setSizePolicy(sizePolicy1)
        self.Box_Prm_2.setMinimumSize(QSize(400, 70))
        self.Box_Prm_2.setMaximumSize(QSize(600, 100))
        self.Box_Prm_2.setFont(font13)
        self.Box_Prm_2.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_2.setTristate(False)

        self.verticalLayout_111.addWidget(self.Box_Prm_2)

        self.Box_Prm_3 = QCheckBox(self.frame_122)
        self.Box_Prm_3.setObjectName(u"Box_Prm_3")
        sizePolicy1.setHeightForWidth(self.Box_Prm_3.sizePolicy().hasHeightForWidth())
        self.Box_Prm_3.setSizePolicy(sizePolicy1)
        self.Box_Prm_3.setMinimumSize(QSize(400, 70))
        self.Box_Prm_3.setMaximumSize(QSize(600, 100))
        self.Box_Prm_3.setFont(font13)
        self.Box_Prm_3.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_3.setTristate(False)

        self.verticalLayout_111.addWidget(self.Box_Prm_3)

        self.Box_Prm_4 = QCheckBox(self.frame_122)
        self.Box_Prm_4.setObjectName(u"Box_Prm_4")
        sizePolicy1.setHeightForWidth(self.Box_Prm_4.sizePolicy().hasHeightForWidth())
        self.Box_Prm_4.setSizePolicy(sizePolicy1)
        self.Box_Prm_4.setMinimumSize(QSize(400, 70))
        self.Box_Prm_4.setMaximumSize(QSize(600, 100))
        self.Box_Prm_4.setFont(font13)
        self.Box_Prm_4.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_4.setTristate(False)

        self.verticalLayout_111.addWidget(self.Box_Prm_4)


        self.horizontalLayout_12.addWidget(self.frame_122)

        self.frame_125 = QFrame(self.frame_21)
        self.frame_125.setObjectName(u"frame_125")
        self.frame_125.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_125.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_125.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_112 = QVBoxLayout(self.frame_125)
        self.verticalLayout_112.setObjectName(u"verticalLayout_112")
        self.Box_Prm_5 = QCheckBox(self.frame_125)
        self.Box_Prm_5.setObjectName(u"Box_Prm_5")
        sizePolicy1.setHeightForWidth(self.Box_Prm_5.sizePolicy().hasHeightForWidth())
        self.Box_Prm_5.setSizePolicy(sizePolicy1)
        self.Box_Prm_5.setMinimumSize(QSize(700, 70))
        self.Box_Prm_5.setMaximumSize(QSize(600, 100))
        self.Box_Prm_5.setFont(font13)
        self.Box_Prm_5.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_5.setTristate(False)

        self.verticalLayout_112.addWidget(self.Box_Prm_5)

        self.Box_Prm_6 = QCheckBox(self.frame_125)
        self.Box_Prm_6.setObjectName(u"Box_Prm_6")
        sizePolicy1.setHeightForWidth(self.Box_Prm_6.sizePolicy().hasHeightForWidth())
        self.Box_Prm_6.setSizePolicy(sizePolicy1)
        self.Box_Prm_6.setMinimumSize(QSize(700, 70))
        self.Box_Prm_6.setMaximumSize(QSize(600, 100))
        self.Box_Prm_6.setFont(font13)
        self.Box_Prm_6.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_6.setTristate(False)

        self.verticalLayout_112.addWidget(self.Box_Prm_6)

        self.Box_Prm_8 = QCheckBox(self.frame_125)
        self.Box_Prm_8.setObjectName(u"Box_Prm_8")
        sizePolicy1.setHeightForWidth(self.Box_Prm_8.sizePolicy().hasHeightForWidth())
        self.Box_Prm_8.setSizePolicy(sizePolicy1)
        self.Box_Prm_8.setMinimumSize(QSize(700, 70))
        self.Box_Prm_8.setMaximumSize(QSize(600, 100))
        font42 = QFont()
        font42.setFamilies([u"DejaVu Sans"])
        font42.setPointSize(21)
        self.Box_Prm_8.setFont(font42)
        self.Box_Prm_8.setToolTipDuration(-1)
        self.Box_Prm_8.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_8.setTristate(False)

        self.verticalLayout_112.addWidget(self.Box_Prm_8)


        self.horizontalLayout_12.addWidget(self.frame_125)


        self.verticalLayout_23.addWidget(self.frame_21)

        self.Box_Prm_7 = QCheckBox(self.sings_mel)
        self.Box_Prm_7.setObjectName(u"Box_Prm_7")
        sizePolicy1.setHeightForWidth(self.Box_Prm_7.sizePolicy().hasHeightForWidth())
        self.Box_Prm_7.setSizePolicy(sizePolicy1)
        self.Box_Prm_7.setMinimumSize(QSize(800, 70))
        self.Box_Prm_7.setMaximumSize(QSize(700, 100))
        self.Box_Prm_7.setFont(font42)
        self.Box_Prm_7.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm_7.setTristate(False)

        self.verticalLayout_23.addWidget(self.Box_Prm_7, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_123 = QFrame(self.sings_mel)
        self.frame_123.setObjectName(u"frame_123")
        self.frame_123.setMaximumSize(QSize(16777215, 100))
        self.frame_123.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_123.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_123.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_114 = QVBoxLayout(self.frame_123)
        self.verticalLayout_114.setObjectName(u"verticalLayout_114")
        self.pushButton_3 = QPushButton(self.frame_123)
        self.pushButton_3.setObjectName(u"pushButton_3")
        sizePolicy1.setHeightForWidth(self.pushButton_3.sizePolicy().hasHeightForWidth())
        self.pushButton_3.setSizePolicy(sizePolicy1)
        self.pushButton_3.setMinimumSize(QSize(400, 70))
        self.pushButton_3.setMaximumSize(QSize(500, 100))
        self.pushButton_3.setFont(font13)
        self.pushButton_3.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_114.addWidget(self.pushButton_3, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_23.addWidget(self.frame_123)

        self.stackedWidget.addWidget(self.sings_mel)
        self.meltype = QWidget()
        self.meltype.setObjectName(u"meltype")
        self.verticalLayout_24 = QVBoxLayout(self.meltype)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.frame_22 = QFrame(self.meltype)
        self.frame_22.setObjectName(u"frame_22")
        self.frame_22.setMaximumSize(QSize(16777215, 80))
        self.frame_22.setFont(font4)
        self.frame_22.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_22.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_22.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_25 = QVBoxLayout(self.frame_22)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.label_11 = QLabel(self.frame_22)
        self.label_11.setObjectName(u"label_11")
        font43 = QFont()
        font43.setFamilies([u"DejaVu Sans"])
        font43.setPointSize(40)
        self.label_11.setFont(font43)
        self.label_11.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_25.addWidget(self.label_11, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_24.addWidget(self.frame_22, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_23 = QFrame(self.meltype)
        self.frame_23.setObjectName(u"frame_23")
        self.frame_23.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_23.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_23.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_26 = QVBoxLayout(self.frame_23)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.Box_Prm = QCheckBox(self.frame_23)
        self.Box_Prm.setObjectName(u"Box_Prm")
        sizePolicy1.setHeightForWidth(self.Box_Prm.sizePolicy().hasHeightForWidth())
        self.Box_Prm.setSizePolicy(sizePolicy1)
        self.Box_Prm.setMinimumSize(QSize(400, 70))
        self.Box_Prm.setMaximumSize(QSize(500, 100))
        self.Box_Prm.setFont(font13)
        self.Box_Prm.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Prm.setTristate(False)

        self.verticalLayout_26.addWidget(self.Box_Prm)

        self.Box_Nodulyrn = QCheckBox(self.frame_23)
        self.Box_Nodulyrn.setObjectName(u"Box_Nodulyrn")
        sizePolicy1.setHeightForWidth(self.Box_Nodulyrn.sizePolicy().hasHeightForWidth())
        self.Box_Nodulyrn.setSizePolicy(sizePolicy1)
        self.Box_Nodulyrn.setMinimumSize(QSize(400, 70))
        self.Box_Nodulyrn.setMaximumSize(QSize(500, 100))
        self.Box_Nodulyrn.setFont(font13)
        self.Box_Nodulyrn.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_26.addWidget(self.Box_Nodulyrn)

        self.Box_Lentigo = QCheckBox(self.frame_23)
        self.Box_Lentigo.setObjectName(u"Box_Lentigo")
        sizePolicy1.setHeightForWidth(self.Box_Lentigo.sizePolicy().hasHeightForWidth())
        self.Box_Lentigo.setSizePolicy(sizePolicy1)
        self.Box_Lentigo.setMinimumSize(QSize(400, 70))
        self.Box_Lentigo.setMaximumSize(QSize(500, 100))
        self.Box_Lentigo.setFont(font13)
        self.Box_Lentigo.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_26.addWidget(self.Box_Lentigo)

        self.Box_Acrolentigo = QCheckBox(self.frame_23)
        self.Box_Acrolentigo.setObjectName(u"Box_Acrolentigo")
        sizePolicy1.setHeightForWidth(self.Box_Acrolentigo.sizePolicy().hasHeightForWidth())
        self.Box_Acrolentigo.setSizePolicy(sizePolicy1)
        self.Box_Acrolentigo.setMinimumSize(QSize(400, 70))
        self.Box_Acrolentigo.setMaximumSize(QSize(500, 100))
        self.Box_Acrolentigo.setFont(font13)
        self.Box_Acrolentigo.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_26.addWidget(self.Box_Acrolentigo)

        self.Box_Subangulyr = QCheckBox(self.frame_23)
        self.Box_Subangulyr.setObjectName(u"Box_Subangulyr")
        sizePolicy1.setHeightForWidth(self.Box_Subangulyr.sizePolicy().hasHeightForWidth())
        self.Box_Subangulyr.setSizePolicy(sizePolicy1)
        self.Box_Subangulyr.setMinimumSize(QSize(400, 70))
        self.Box_Subangulyr.setMaximumSize(QSize(500, 100))
        font44 = QFont()
        font44.setFamilies([u"DejaVu Sans"])
        font44.setPointSize(27)
        font44.setBold(False)
        self.Box_Subangulyr.setFont(font44)
        self.Box_Subangulyr.setStyleSheet(u"QCheckBox {\n"
"    spacing: 30px;\n"
"\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QCheckBox:pressed {\n"
"    spacing: 10px; /* \u041c\u0435\u043d\u044c\u0448\u0435\u0435 \u0440\u0430\u0441\u0441\u0442\u043e\u044f\u043d\u0438\u0435 \u043f\u0440\u0438 \u043d\u0430\u0436\u0430\u0442\u0438\u0438 */\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255))"
                        ";\n"
"}\n"
"\n"
"QCheckBox::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"	margin-left: 30px;\n"
"    width: 35px;\n"
"    height: 35px;\n"
"    border-radius: 20px;\n"
"    border: 3px solid ;\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"/* \u0421\u0442\u0438\u043b\u044c \u043f\u0440"
                        "\u0438 \u043d\u0430\u0432\u0435\u0434\u0435\u043d\u0438\u0438 */\n"
"QCheckBox::indicator:hover {\n"
"  \n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 239, 255, 255), stop:0.107872 rgba(0, 234, 255, 243), stop:0.260933 rgba(0, 245, 255, 226), stop:0.402332 rgba(0, 247, 255, 204), stop:0.727 rgba(16, 240, 255, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"QCheckBox::indicator:checked {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 rgba(0, 255, 12, 255), stop:0.107872 rgba(73, 255, 0, 243), stop:0.260933 rgba(82, 255, 0, 226), stop:0.402332 rgba(74, 255, 0, 204), stop:0.727 rgba(16, 255, 116, 151), stop:1 rgba(255, 255, 255, 0));\n"
"	border-color: rgba(191, 64, 64, 0);\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.Box_Subangulyr.setTristate(False)

        self.verticalLayout_26.addWidget(self.Box_Subangulyr)


        self.verticalLayout_24.addWidget(self.frame_23, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_24 = QFrame(self.meltype)
        self.frame_24.setObjectName(u"frame_24")
        self.frame_24.setMinimumSize(QSize(600, 0))
        self.frame_24.setMaximumSize(QSize(16777215, 100))
        self.frame_24.setStyleSheet(u"background-color: rgba(191, 64, 64, 0);")
        self.frame_24.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_47 = QHBoxLayout(self.frame_24)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.push_backButton_10 = QPushButton(self.frame_24)
        self.push_backButton_10.setObjectName(u"push_backButton_10")
        sizePolicy1.setHeightForWidth(self.push_backButton_10.sizePolicy().hasHeightForWidth())
        self.push_backButton_10.setSizePolicy(sizePolicy1)
        self.push_backButton_10.setMinimumSize(QSize(400, 70))
        self.push_backButton_10.setMaximumSize(QSize(500, 100))
        self.push_backButton_10.setFont(font13)
        self.push_backButton_10.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.797468 rgba(255, 195, 16, 151), stop:0.85443 rgba(255, 191, 0, 204), stop:0.926582 rgba(255, 191, 0, 226), stop:0.970886 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	background-color: q"
                        "radialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_47.addWidget(self.push_backButton_10)

        self.pushButton_2 = QPushButton(self.frame_24)
        self.pushButton_2.setObjectName(u"pushButton_2")
        sizePolicy1.setHeightForWidth(self.pushButton_2.sizePolicy().hasHeightForWidth())
        self.pushButton_2.setSizePolicy(sizePolicy1)
        self.pushButton_2.setMinimumSize(QSize(400, 70))
        self.pushButton_2.setMaximumSize(QSize(500, 100))
        self.pushButton_2.setFont(font13)
        self.pushButton_2.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.horizontalLayout_47.addWidget(self.pushButton_2)


        self.verticalLayout_24.addWidget(self.frame_24, 0, Qt.AlignmentFlag.AlignHCenter)

        self.stackedWidget.addWidget(self.meltype)
        self._12_head_confirmation = QWidget()
        self._12_head_confirmation.setObjectName(u"_12_head_confirmation")
        self.verticalLayout_119 = QVBoxLayout(self._12_head_confirmation)
        self.verticalLayout_119.setObjectName(u"verticalLayout_119")
        self.frame_387 = QFrame(self._12_head_confirmation)
        self.frame_387.setObjectName(u"frame_387")
        self.frame_387.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_387.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_323 = QVBoxLayout(self.frame_387)
        self.verticalLayout_323.setObjectName(u"verticalLayout_323")
        self.label_179 = QLabel(self.frame_387)
        self.label_179.setObjectName(u"label_179")
        self.label_179.setMaximumSize(QSize(16777215, 100))
        self.label_179.setFont(font6)
        self.label_179.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_323.addWidget(self.label_179, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_388 = QFrame(self.frame_387)
        self.frame_388.setObjectName(u"frame_388")
        self.frame_388.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_388.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_138 = QHBoxLayout(self.frame_388)
        self.horizontalLayout_138.setObjectName(u"horizontalLayout_138")
        self.frame_389 = QFrame(self.frame_388)
        self.frame_389.setObjectName(u"frame_389")
        self.frame_389.setMaximumSize(QSize(700, 16777215))
        self.frame_389.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_389.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_324 = QVBoxLayout(self.frame_389)
        self.verticalLayout_324.setObjectName(u"verticalLayout_324")
        self.frame_390 = QFrame(self.frame_389)
        self.frame_390.setObjectName(u"frame_390")
        self.frame_390.setMaximumSize(QSize(16777215, 70))
        self.frame_390.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_390.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_325 = QVBoxLayout(self.frame_390)
        self.verticalLayout_325.setObjectName(u"verticalLayout_325")
        self.label_180 = QLabel(self.frame_390)
        self.label_180.setObjectName(u"label_180")
        self.label_180.setFont(font16)
        self.label_180.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_325.addWidget(self.label_180)


        self.verticalLayout_324.addWidget(self.frame_390, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_391 = QFrame(self.frame_389)
        self.frame_391.setObjectName(u"frame_391")
        self.frame_391.setMaximumSize(QSize(519, 16777215))
        self.frame_391.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_391.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_139 = QHBoxLayout(self.frame_391)
        self.horizontalLayout_139.setObjectName(u"horizontalLayout_139")
        self.label_181 = QLabel(self.frame_391)
        self.label_181.setObjectName(u"label_181")
        self.label_181.setMinimumSize(QSize(500, 400))
        self.label_181.setMaximumSize(QSize(500, 500))
        self.label_181.setStyleSheet(u"QLabel{\n"
"	border-radius: 20px;\n"
"}")
        self.label_181.setScaledContents(True)

        self.horizontalLayout_139.addWidget(self.label_181, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_324.addWidget(self.frame_391, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_138.addWidget(self.frame_389)

        self.frame_392 = QFrame(self.frame_388)
        self.frame_392.setObjectName(u"frame_392")
        self.frame_392.setMinimumSize(QSize(0, 0))
        self.frame_392.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_392.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_326 = QVBoxLayout(self.frame_392)
        self.verticalLayout_326.setObjectName(u"verticalLayout_326")
        self.frame_393 = QFrame(self.frame_392)
        self.frame_393.setObjectName(u"frame_393")
        self.frame_393.setMaximumSize(QSize(16777215, 70))
        self.frame_393.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_393.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_327 = QVBoxLayout(self.frame_393)
        self.verticalLayout_327.setObjectName(u"verticalLayout_327")
        self.label_182 = QLabel(self.frame_393)
        self.label_182.setObjectName(u"label_182")
        self.label_182.setFont(font16)
        self.label_182.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_327.addWidget(self.label_182)


        self.verticalLayout_326.addWidget(self.frame_393)

        self.frame_394 = QFrame(self.frame_392)
        self.frame_394.setObjectName(u"frame_394")
        self.frame_394.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_394.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_328 = QVBoxLayout(self.frame_394)
        self.verticalLayout_328.setObjectName(u"verticalLayout_328")
        self.label_14 = QLabel(self.frame_394)
        self.label_14.setObjectName(u"label_14")
        font45 = QFont()
        font45.setFamilies([u"DejaVu Sans"])
        font45.setPointSize(34)
        self.label_14.setFont(font45)
        self.label_14.setStyleSheet(u"\n"
"color: rgb(255, 255, 255);")

        self.verticalLayout_328.addWidget(self.label_14, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_326.addWidget(self.frame_394)


        self.horizontalLayout_138.addWidget(self.frame_392)


        self.verticalLayout_323.addWidget(self.frame_388, 0, Qt.AlignmentFlag.AlignHCenter)

        self.frame_395 = QFrame(self.frame_387)
        self.frame_395.setObjectName(u"frame_395")
        self.frame_395.setMinimumSize(QSize(0, 100))
        self.frame_395.setMaximumSize(QSize(16777215, 100))
        self.frame_395.setFont(font10)
        self.frame_395.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_395.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_140 = QHBoxLayout(self.frame_395)
        self.horizontalLayout_140.setObjectName(u"horizontalLayout_140")
        self.push_backButton_11 = QPushButton(self.frame_395)
        self.push_backButton_11.setObjectName(u"push_backButton_11")
        self.push_backButton_11.setMinimumSize(QSize(300, 70))
        self.push_backButton_11.setFont(font26)
        self.push_backButton_11.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0.27, y1:0, x2:0.58, y2:1, stop:0 rgba(255, 178, 102, 255), stop:1 rgba(82, 64, 0, 255));\n"
"	color: rgb(255, 255, 255);\n"
"	background-color: rgb(113, 113, 113);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(61, 18, 0, 255), stop:1 rgba(255, 192, 2, 255));\n"
"\n"
"	\n"
"\n"
"	\n"
"	\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(29, 212, 194, 0), stop:0.768817 rgba(33, 154, 142, 151), stop:0.828725 rgba(33, 154, 142, 204), stop:0.8861 rgba(32, 154, 142, 226), stop:0.970149 rgba(33, 154, 142, 243), stop:1 rgba(33, 154, 142, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:1, x2:0.51, y2:0, stop:0 rgba(255, 192, 2, 255), stop:1 rgba(61, 18, 0, 255));\n"
"\n"
"	backg"
                        "round-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.horizontalLayout_140.addWidget(self.push_backButton_11, 0, Qt.AlignmentFlag.AlignHCenter)

        self.btn_open_camera = QPushButton(self.frame_395)
        self.btn_open_camera.setObjectName(u"btn_open_camera")
        self.btn_open_camera.setMinimumSize(QSize(400, 70))
        self.btn_open_camera.setFont(font7)
        self.btn_open_camera.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")

        self.horizontalLayout_140.addWidget(self.btn_open_camera)

        self.pushButton_118 = QPushButton(self.frame_395)
        self.pushButton_118.setObjectName(u"pushButton_118")
        self.pushButton_118.setMinimumSize(QSize(400, 70))
        self.pushButton_118.setMaximumSize(QSize(16777215, 16777215))
        self.pushButton_118.setFont(font26)
        self.pushButton_118.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.pushButton_118.setIconSize(QSize(13, 16))

        self.horizontalLayout_140.addWidget(self.pushButton_118, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_323.addWidget(self.frame_395)


        self.verticalLayout_119.addWidget(self.frame_387)

        self.stackedWidget.addWidget(self._12_head_confirmation)
        self._9final = QWidget()
        self._9final.setObjectName(u"_9final")
        self.horizontalLayout_17 = QHBoxLayout(self._9final)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.frame_36 = QFrame(self._9final)
        self.frame_36.setObjectName(u"frame_36")
        self.frame_36.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_36.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_40 = QVBoxLayout(self.frame_36)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.frame_120 = QFrame(self.frame_36)
        self.frame_120.setObjectName(u"frame_120")
        self.frame_120.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_120.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_107 = QVBoxLayout(self.frame_120)
        self.verticalLayout_107.setObjectName(u"verticalLayout_107")
        self.label_24 = QLabel(self.frame_120)
        self.label_24.setObjectName(u"label_24")
        font46 = QFont()
        font46.setFamilies([u"DejaVu Sans"])
        font46.setPointSize(21)
        font46.setBold(True)
        self.label_24.setFont(font46)
        self.label_24.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_107.addWidget(self.label_24)


        self.verticalLayout_40.addWidget(self.frame_120)

        self.frame_44 = QFrame(self.frame_36)
        self.frame_44.setObjectName(u"frame_44")
        self.frame_44.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_44.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_43 = QVBoxLayout(self.frame_44)
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.label_name3 = QLabel(self.frame_44)
        self.label_name3.setObjectName(u"label_name3")
        self.label_name3.setFont(font36)
        self.label_name3.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_43.addWidget(self.label_name3)


        self.verticalLayout_40.addWidget(self.frame_44)

        self.line_3 = QFrame(self.frame_36)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0.761364, stop:0 rgba(189, 189, 189, 255), stop:1 rgba(118, 118, 118, 255));\n"
"border-radius: 10px;\n"
"")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_40.addWidget(self.line_3)

        self.frame_121 = QFrame(self.frame_36)
        self.frame_121.setObjectName(u"frame_121")
        self.frame_121.setMaximumSize(QSize(16777215, 60))
        self.frame_121.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_121.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_108 = QVBoxLayout(self.frame_121)
        self.verticalLayout_108.setObjectName(u"verticalLayout_108")
        self.label_21 = QLabel(self.frame_121)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMaximumSize(QSize(16777215, 16777215))
        font47 = QFont()
        font47.setFamilies([u"DejaVu Sans"])
        font47.setPointSize(19)
        font47.setBold(True)
        self.label_21.setFont(font47)
        self.label_21.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_108.addWidget(self.label_21)


        self.verticalLayout_40.addWidget(self.frame_121)

        self.frame_45 = QFrame(self.frame_36)
        self.frame_45.setObjectName(u"frame_45")
        self.frame_45.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_45.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_44 = QVBoxLayout(self.frame_45)
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.label_22 = QLabel(self.frame_45)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMaximumSize(QSize(16777215, 150))
        font48 = QFont()
        font48.setFamilies([u"DejaVu Sans"])
        font48.setPointSize(18)
        self.label_22.setFont(font48)
        self.label_22.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_44.addWidget(self.label_22)


        self.verticalLayout_40.addWidget(self.frame_45)

        self.line_4 = QFrame(self.frame_36)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:0.761364, stop:0 rgba(189, 189, 189, 255), stop:1 rgba(118, 118, 118, 255));\n"
"border-radius: 10px;\n"
"")
        self.line_4.setFrameShape(QFrame.Shape.HLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_40.addWidget(self.line_4)

        self.frame_46 = QFrame(self.frame_36)
        self.frame_46.setObjectName(u"frame_46")
        self.frame_46.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_46.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_45 = QVBoxLayout(self.frame_46)
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.label_13 = QLabel(self.frame_46)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setFont(font48)
        self.label_13.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_45.addWidget(self.label_13)

        self.label_23 = QLabel(self.frame_46)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setFont(font48)
        self.label_23.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_45.addWidget(self.label_23)


        self.verticalLayout_40.addWidget(self.frame_46)

        self.frame_47 = QFrame(self.frame_36)
        self.frame_47.setObjectName(u"frame_47")
        font49 = QFont()
        font49.setFamilies([u"DejaVu Sans"])
        self.frame_47.setFont(font49)
        self.frame_47.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_47.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_46 = QVBoxLayout(self.frame_47)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")

        self.verticalLayout_40.addWidget(self.frame_47)


        self.horizontalLayout_17.addWidget(self.frame_36)

        self.frame_43 = QFrame(self._9final)
        self.frame_43.setObjectName(u"frame_43")
        self.frame_43.setMinimumSize(QSize(800, 0))
        self.frame_43.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_43.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_41 = QVBoxLayout(self.frame_43)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.frame_48 = QFrame(self.frame_43)
        self.frame_48.setObjectName(u"frame_48")
        self.frame_48.setMinimumSize(QSize(0, 0))
        self.frame_48.setMaximumSize(QSize(16777215, 100))
        self.frame_48.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_48.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_47 = QVBoxLayout(self.frame_48)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.label_26 = QLabel(self.frame_48)
        self.label_26.setObjectName(u"label_26")
        font50 = QFont()
        font50.setFamilies([u"DejaVu Sans"])
        font50.setPointSize(38)
        self.label_26.setFont(font50)
        self.label_26.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.verticalLayout_47.addWidget(self.label_26, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_41.addWidget(self.frame_48)

        self.frame_49 = QFrame(self.frame_43)
        self.frame_49.setObjectName(u"frame_49")
        self.frame_49.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_49.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_48 = QVBoxLayout(self.frame_49)
        self.verticalLayout_48.setObjectName(u"verticalLayout_48")
        self.label_27 = QLabel(self.frame_49)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setMinimumSize(QSize(450, 400))
        self.label_27.setMaximumSize(QSize(600, 500))
        self.label_27.setPixmap(QPixmap(u"src/images/unnamed.jpg"))
        self.label_27.setScaledContents(True)

        self.verticalLayout_48.addWidget(self.label_27, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_41.addWidget(self.frame_49)

        self.frame_50 = QFrame(self.frame_43)
        self.frame_50.setObjectName(u"frame_50")
        self.frame_50.setMaximumSize(QSize(16777215, 300))
        self.frame_50.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_50.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_21 = QHBoxLayout(self.frame_50)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.frame_53 = QFrame(self.frame_50)
        self.frame_53.setObjectName(u"frame_53")
        self.frame_53.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_53.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_49 = QVBoxLayout(self.frame_53)
        self.verticalLayout_49.setObjectName(u"verticalLayout_49")
        self.pushButton = QPushButton(self.frame_53)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(220, 100))
        self.pushButton.setMaximumSize(QSize(190, 100))
        font51 = QFont()
        font51.setFamilies([u"DejaVu Sans"])
        font51.setPointSize(20)
        font51.setWeight(QFont.Medium)
        self.pushButton.setFont(font51)
        self.pushButton.setStyleSheet(u"QPushButton{\n"
"	\n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(12, 92, 0, 255));\n"
"	background-color: rgb(0, 176, 132);\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid white;\n"
"}\n"
"\n"
"\n"
"QPushButton::hover {\n"
"    \n"
"	background-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2:1, stop:0 rgba(32, 247, 2, 255), stop:0.520202 rgba(11, 88, 0, 255), stop:1 rgba(3, 26, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 255, 119, 150), stop:0.956067 rgba(0, 255, 119, 226), stop:0.981481 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.495, y1:1, x2:0.535, y2:0, stop:0 rgba(32, 247, 2, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	backgro"
                        "und-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.818, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.653378 rgba(0, 255, 119, 150), stop:0.866002 rgba(0, 255, 119, 226), stop:0.940199 rgba(0, 255, 119, 243), stop:1 rgba(0, 255, 121, 255));\n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")

        self.verticalLayout_49.addWidget(self.pushButton, 0, Qt.AlignmentFlag.AlignLeft)


        self.horizontalLayout_21.addWidget(self.frame_53)

        self.frame_54 = QFrame(self.frame_50)
        self.frame_54.setObjectName(u"frame_54")
        self.frame_54.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_54.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_50 = QVBoxLayout(self.frame_54)
        self.verticalLayout_50.setObjectName(u"verticalLayout_50")
        self.PDF_button = QPushButton(self.frame_54)
        self.PDF_button.setObjectName(u"PDF_button")
        self.PDF_button.setMinimumSize(QSize(220, 100))
        self.PDF_button.setMaximumSize(QSize(16777215, 100))
        self.PDF_button.setFont(font51)
        self.PDF_button.setStyleSheet(u"QPushButton{\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"	background-color: rgb(26, 6, 154);\n"
"}\n"
"QPushButton::hover {\n"
"	\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(29, 212, 194, 0), stop:0.547561 rgba(13, 0, 255, 151), stop:0.660976 rgba(13, 0, 255, 204), stop:0.786585 rgba(13, 0, 255, 226), stop:0.87439 rgba(13, 0, 255, 243), stop:1 rgba(14, 0, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_50.addWidget(self.PDF_button, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_21.addWidget(self.frame_54)

        self.frame_55 = QFrame(self.frame_50)
        self.frame_55.setObjectName(u"frame_55")
        self.frame_55.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_55.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_51 = QVBoxLayout(self.frame_55)
        self.verticalLayout_51.setObjectName(u"verticalLayout_51")
        self.button_end_session = QPushButton(self.frame_55)
        self.button_end_session.setObjectName(u"button_end_session")
        self.button_end_session.setMinimumSize(QSize(220, 100))
        self.button_end_session.setMaximumSize(QSize(16777215, 100))
        font52 = QFont()
        font52.setFamilies([u"DejaVu Sans"])
        font52.setPointSize(20)
        font52.setWeight(QFont.Medium)
        font52.setUnderline(False)
        self.button_end_session.setFont(font52)
        self.button_end_session.setStyleSheet(u"QPushButton{\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	background-color: rgb(165, 29, 45);\n"
"	border-color: 3px white;\n"
"}\n"
"QPushButton::hover {\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.026, fx:0.5, fy:0.5, stop:0 rgba(29, 212, 194, 0), stop:0.472727 rgba(255, 55, 55, 151), stop:0.581818 rgba(255, 55, 55, 204), stop:0.690909 rgba(255, 53, 53, 226), stop:0.795152 rgba(255, 55, 55, 243), stop:1 rgba(255, 55, 55, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.833, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.722368 rgba(255, 195, 16, 151), stop:0.806907 rgba(255, 191, 0, 204), stop:0.89011 rgba(255, 191, 0, 226), stop:0.951334 rgba(255, 191, 0, 243), stop:1 rgba(255, 192, 0, 255));\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_51.addWidget(self.button_end_session, 0, Qt.AlignmentFlag.AlignRight)


        self.horizontalLayout_21.addWidget(self.frame_55)


        self.verticalLayout_41.addWidget(self.frame_50)


        self.horizontalLayout_17.addWidget(self.frame_43)

        self.stackedWidget.addWidget(self._9final)

        self.verticalLayout_14.addWidget(self.stackedWidget)


        self.horizontalLayout_2.addWidget(self.Central)

        self.Right_menu = QFrame(self.Main_body)
        self.Right_menu.setObjectName(u"Right_menu")
        self.Right_menu.setMaximumSize(QSize(180, 16777215))
        self.Right_menu.setStyleSheet(u"")
        self.Right_menu.setFrameShape(QFrame.Shape.StyledPanel)
        self.Right_menu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.Right_menu)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.button_setting = QPushButton(self.Right_menu)
        self.button_setting.setObjectName(u"button_setting")
        self.button_setting.setMinimumSize(QSize(90, 90))
        self.button_setting.setMaximumSize(QSize(70, 70))
        self.button_setting.setFont(font4)
        self.button_setting.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/images/src/images/icons-settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.button_setting.setIcon(icon2)
        self.button_setting.setIconSize(QSize(60, 60))
        self.button_setting.setCheckable(False)
        self.button_setting.setChecked(False)
        self.button_setting.setAutoRepeat(False)
        self.button_setting.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.button_setting, 0, Qt.AlignmentFlag.AlignRight)

        self.button_home = QPushButton(self.Right_menu)
        self.button_home.setObjectName(u"button_home")
        self.button_home.setMinimumSize(QSize(90, 90))
        self.button_home.setMaximumSize(QSize(70, 70))
        self.button_home.setSizeIncrement(QSize(0, 0))
        self.button_home.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/images/src/images/icons8-home-96.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.button_home.setIcon(icon3)
        self.button_home.setIconSize(QSize(60, 60))
        self.button_home.setCheckable(False)
        self.button_home.setChecked(False)
        self.button_home.setAutoRepeat(False)
        self.button_home.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.button_home, 0, Qt.AlignmentFlag.AlignRight)

        self.pushButton_4 = QPushButton(self.Right_menu)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setMinimumSize(QSize(90, 90))
        self.pushButton_4.setMaximumSize(QSize(70, 70))
        self.pushButton_4.setSizeIncrement(QSize(100, 100))
        self.pushButton_4.setStyleSheet(u"QPushButton{\n"
"	background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 38, 255, 255), stop:1 					rgba(0, 15, 135, 255));\n"
"background-color: rgb(30, 70, 91);\n"
"\n"
"	color: rgb(255, 255, 255);\n"
"	border-radius: 20px;\n"
"	border: 3px solid black;\n"
"	border-color: 3px white;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 29, 255, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:1.008, fx:0.5, fy:0.5, stop:0 rgba(255, 255, 255, 0), stop:0.910042 rgba(0, 251, 255, 150), stop:0.956067 rgba(0, 251, 255, 226), stop:0.981481 rgba(0, 251, 255, 243), stop:1 rgba(0, 249, 255, 255));\n"
"}\n"
"\n"
"QPushButton::pressed{\n"
"	background-color: qlineargradient(spread:pad, x1:0.507, y1:0, x2:0.517, y2:1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 29, 255, 255));\n"
"border-color: qlineargradient(spread:pad, x1:0.5, y1:0.00568182, x2:0.51, y2"
                        ":1, stop:0 rgba(0, 0, 0, 255), stop:1 rgba(0, 0, 0, 255));\n"
"	background-color: qradialgradient(spread:pad, cx:0.5, cy:0.5, radius:0.646, fx:0.5, fy:0.5, stop:0 rgba(255, 193, 80, 0), stop:0.308294 rgba(95, 255, 255, 65), stop:0.738717 rgba(95, 255, 255, 150), stop:0.959311 rgba(95, 255, 255, 226), stop:0.981481 rgba(95, 255, 255, 243), stop:1 rgba(95, 253, 255, 255));\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/images/src/images/icons8-information.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon4)
        self.pushButton_4.setIconSize(QSize(60, 60))
        self.pushButton_4.setCheckable(False)
        self.pushButton_4.setChecked(False)
        self.pushButton_4.setAutoRepeat(False)
        self.pushButton_4.setAutoExclusive(False)

        self.verticalLayout.addWidget(self.pushButton_4)


        self.horizontalLayout_2.addWidget(self.Right_menu)


        self.verticalLayout_7.addWidget(self.Main_body)

        self.Main_footer = QFrame(Widget)
        self.Main_footer.setObjectName(u"Main_footer")
        self.Main_footer.setMinimumSize(QSize(0, 100))
        self.Main_footer.setMaximumSize(QSize(16777215, 80))
        self.Main_footer.setStyleSheet(u"\n"
"background-color: rgba(191, 64, 64, 0);")
        self.Main_footer.setFrameShape(QFrame.Shape.StyledPanel)
        self.Main_footer.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.Main_footer)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.frame_52 = QFrame(self.Main_footer)
        self.frame_52.setObjectName(u"frame_52")
        self.frame_52.setMinimumSize(QSize(0, 100))
        self.frame_52.setMaximumSize(QSize(250, 100))
        self.frame_52.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_52.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_66 = QVBoxLayout(self.frame_52)
        self.verticalLayout_66.setSpacing(6)
        self.verticalLayout_66.setObjectName(u"verticalLayout_66")
        self.verticalLayout_66.setContentsMargins(-1, -1, -1, 9)
        self.label_38 = QLabel(self.frame_52)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setMaximumSize(QSize(180, 16777215))
        self.label_38.setPixmap(QPixmap(u"src/images/Lemt_logo.png"))
        self.label_38.setScaledContents(True)

        self.verticalLayout_66.addWidget(self.label_38, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_19.addWidget(self.frame_52, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_7.addWidget(self.Main_footer)


        self.retranslateUi(Widget)

        self.stackedWidget.setCurrentIndex(25)
        self.box_doc.setCurrentIndex(-1)
        self.box_pacient.setCurrentIndex(-1)
        self.sex_Box.setCurrentIndex(-1)
        self.Box_Hypochondrium.setCurrentIndex(-1)
        self.Box_Scapular_2.setCurrentIndex(-1)
        self.Box_Lob_6.setCurrentIndex(-1)
        self.Box_Lob_7.setCurrentIndex(-1)
        self.Box_nose_3.setCurrentIndex(-1)
        self.Box_Lob_8.setCurrentIndex(-1)
        self.Box_nose_4.setCurrentIndex(-1)
        self.Box_Lob.setCurrentIndex(-1)
        self.Box_nose.setCurrentIndex(-1)
        self.Box_lip.setCurrentIndex(-1)
        self.Box_Chin.setCurrentIndex(-1)
        self.Box_jaw.setCurrentIndex(-1)
        self.Box_ear.setCurrentIndex(-1)
        self.Box_Back_head.setCurrentIndex(-1)
        self.Box_Thoracic.setCurrentIndex(-1)
        self.Box_Submandibular.setCurrentIndex(-1)
        self.Box_Anterolateral.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(Widget)
    # setupUi

    def retranslateUi(self, Widget):
        Widget.setWindowTitle(QCoreApplication.translate("Widget", u"Widget", None))
        self.label_3.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p><span style=\" font-size:30pt; font-style:normal;\">\u0420\u043e\u0434\u0438\u043d\u043a\u0430</span></p></body></html>", None))
        self.label_doctor.setText("")
        self.label.setText(QCoreApplication.translate("Widget", u"\u041b\u0435\u0447\u0430\u0449\u0438\u0439 \u0432\u0440\u0430\u0447", None))
        self.box_doc.setItemText(0, QCoreApplication.translate("Widget", u"\u0421\u0442\u0430\u0440\u043e\u0432\u043e\u0439\u0442\u043e\u0432 \u041a. \u0418.", None))
        self.box_doc.setItemText(1, QCoreApplication.translate("Widget", u"\u041c\u0430\u043a\u0430\u0440\u043e\u0432 \u0410. \u041d.", None))
        self.box_doc.setItemText(2, QCoreApplication.translate("Widget", u"\u0413\u043e\u0440\u0431\u0430\u0447 \u0414. \u0412.", None))
        self.box_doc.setItemText(3, QCoreApplication.translate("Widget", u"\u0411\u043e\u0440\u0437\u0434\u043e\u0432 \u0412. \u041c.", None))

        self.box_doc.setPlaceholderText(QCoreApplication.translate("Widget", u"         \u0412\u044b\u0431\u0435\u0440\u0438\u0442\u0435 \u0432\u0440\u0430\u0447\u0430", None))
        self.pushButton_6.setText(QCoreApplication.translate("Widget", u"\u0414\u0430\u043b\u0435\u0435", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("Widget", u"\u044b\u0443\u0430\u0443\u044b\u0430\u0443", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("Widget", u"\u044b\u0430\u0443\u044b\u0443\u0430\u0443\u044b\u0430", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("Widget", u"\u044b\u0430\u0443\u0430\u044b\u0430", None))

        self.checkBox_3.setText(QCoreApplication.translate("Widget", u"CheckBox", None))
        self.checkBox.setText(QCoreApplication.translate("Widget", u"CheckBox", None))
        self.checkBox_19.setText(QCoreApplication.translate("Widget", u"CheckBox", None))
        self.pushButton_14.setText(QCoreApplication.translate("Widget", u"PushButton", None))
        self.label_98.setText(QCoreApplication.translate("Widget", u"\u0420\u0430\u0437\u043c\u0435\u0440\u044b", None))
        self.label_99.setText(QCoreApplication.translate("Widget", u"\u041c\u0438\u043d\u0438\u043c\u0443\u043c", None))
        self.label_100.setText("")
        self.label_101.setText(QCoreApplication.translate("Widget", u"\u041c\u0430\u043a\u0441\u0438\u043c\u0443\u043c", None))
        self.label_102.setText(QCoreApplication.translate("Widget", u"TextLabel", None))
        self.button_doc_notes.setText(QCoreApplication.translate("Widget", u"\u0410\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0443\u0447\u0435\u0442\u043d\u044b\u0435 \u0437\u0430\u043f\u0438\u0441\u0438 \u0432\u0440\u0430\u0447\u0435\u0439", None))
        self.pushButton_42.setText(QCoreApplication.translate("Widget", u"\u0410\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0443\u0447\u0435\u0442\u043d\u044b\u0435 \u0437\u0430\u043f\u0438\u0441\u0438 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u043e\u0432", None))
        self.pushButton_43.setText(QCoreApplication.translate("Widget", u"\u0423\u0447\u0440\u0435\u0436\u0434\u0435\u043d\u0438\u0435 \u0437\u0434\u0440\u0430\u0432\u043e\u043e\u0445\u0440\u0430\u043d\u0435\u043d\u0438\u044f", None))
        self.pushButton_45.setText("")
        self.pushButton_44.setText("")
        self.label_51.setText(QCoreApplication.translate("Widget", u"\u0410\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u0438\u0432\u043d\u044b\u0435 \u0443\u0447\u0435\u0442\u043d\u044b\u0435 \u0437\u0430\u043f\u0438\u0441\u0438 \u0432\u0440\u0430\u0447\u0435\u0439", None))
        self.label_55.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u043f\u0440\u043e\u0444\u0438\u043b\u044c \u0432\u0440\u0430\u0447\u0430", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Widget", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Widget", u"\u0418\u043c\u044f", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Widget", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None));
        self.label_52.setText(QCoreApplication.translate("Widget", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0444\u0430\u043c\u0438\u043b\u0438\u044e \u0432\u0440\u0430\u0447\u0430:", None))
        self._Docname_Edit.setPlaceholderText("")
        self.label_53.setText(QCoreApplication.translate("Widget", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0438\u043c\u044f \u0432\u0440\u0430\u0447\u0430:", None))
        self.label_54.setText(QCoreApplication.translate("Widget", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043e\u0442\u0447\u0435\u0441\u0442\u0432\u043e  \u0432\u0440\u0430\u0447\u0430:", None))
        self.save_Doc_name.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.delete_button.setText(QCoreApplication.translate("Widget", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.pushButton_22.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_25.setText(QCoreApplication.translate("Widget", u"\u041f\u0430\u0446\u0438\u0435\u043d\u0442", None))
        self.box_pacient.setItemText(0, QCoreApplication.translate("Widget", u"\u0411\u0435\u0440\u0434\u043d\u0438\u043a\u043e\u0432\u0430 \u0410. \u041c.", None))
        self.box_pacient.setItemText(1, QCoreApplication.translate("Widget", u"\u0421\u0435\u043c\u0438\u043d\u044e\u043a \u041c. \u041a.", None))
        self.box_pacient.setItemText(2, QCoreApplication.translate("Widget", u"\u041b\u0435\u043e\u043d\u0442\u044c\u0435\u0432 \u0412. \u041f.", None))
        self.box_pacient.setItemText(3, QCoreApplication.translate("Widget", u"\u041a\u0430\u0437\u0430\u043a\u043e\u0432 \u041f. \u0412.", None))

        self.box_pacient.setPlaceholderText(QCoreApplication.translate("Widget", u"       \u0412\u044b\u0431\u0435\u0440\u0438\u0442\u0435 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430 ", None))
        self.pushButton_7.setText(QCoreApplication.translate("Widget", u"\u041d\u043e\u0432\u043e\u0435 \u043f\u043e\u0441\u0435\u0449\u0435\u043d\u0438\u0435", None))
        self.push_backButton_1.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_9.setText(QCoreApplication.translate("Widget", u"\u041f\u0430\u0446\u0438\u0435\u043d\u0442", None))
        self.label_31.setText(QCoreApplication.translate("Widget", u"\u0418\u043c\u044f", None))
        self.label_32.setText(QCoreApplication.translate("Widget", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        self.label_33.setText(QCoreApplication.translate("Widget", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.label_34.setText(QCoreApplication.translate("Widget", u"\u0412\u043e\u0437\u0440\u0430\u0441\u0442", None))
        self.label_35.setText(QCoreApplication.translate("Widget", u"\u041f\u043e\u043b", None))
        self.label_36.setText(QCoreApplication.translate("Widget", u"ID", None))
        self.sex_Box.setItemText(0, QCoreApplication.translate("Widget", u"\u041c\u0443\u0436\u0441\u043a\u043e\u0439", None))
        self.sex_Box.setItemText(1, QCoreApplication.translate("Widget", u"\u0416\u0435\u043d\u0441\u043a\u0438\u0439", None))

        self.push_backButton_2.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.Button_save_pacient.setText(QCoreApplication.translate("Widget", u"\u0414\u0430\u043b\u0435\u0435", None))
        self.label_57.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p><span style=\" color:#ffffff;\">\u0410\u043d\u0430\u043c\u043d\u0435\u0437 \u0436\u0438\u0437\u043d\u0438</span></p></body></html>", None))
        self.checkBox_5.setText(QCoreApplication.translate("Widget", u"\u041f\u0440\u043e\u0444\u0435\u0441\u0441\u0438\u043e\u043d\u0430\u043b\u044c\u043d\u044b\u0439 \u0441\u043f\u043e\u0440\u0442\u0441\u043c\u0435\u043d\n"
"\u043d\u0430 \u043e\u0442\u043a\u0440\u044b\u0442\u043e\u043c \u0432\u043e\u0437\u0434\u0443\u0445\u0435", None))
        self.checkBox_6.setText(QCoreApplication.translate("Widget", u"\u041c\u0435\u0434\u0438\u0446\u0438\u043d\u0441\u043a\u0438\u0439 \u0440\u0430\u0431\u043e\u0442\u043d\u0438\u043a \u043d\u0430\n"
"\u0438\u043c\u043c\u0443\u043d\u043e\u0441\u0443\u043f\u0440\u0435\u0441\u0441\u0438\u0432\u043d\u043e\u0439 \u0442\u0435\u0440\u0430\u043f\u0438\u0438", None))
        self.checkBox_7.setText(QCoreApplication.translate("Widget", u"\u0421\u0435\u043c\u0435\u0439\u043d\u044b\u0439 \u0430\u043d\u0430\u043c\u043d\u0435\u0437 \u043c\u0435\u043b\u0430\u043d\u043e\u043c\u044b\n"
"(1 \u0440\u043e\u0434\u0441\u0442\u0432\u0435\u043d\u043d\u0438\u043a \u043f\u0435\u0440\u0432\u043e\u0439 \u043b\u0438\u043d\u0438\u0438)", None))
#if QT_CONFIG(tooltip)
        self.checkBox_2.setToolTip(QCoreApplication.translate("Widget", u"<html><head/><body><p>\u0420\u0430\u0431\u043e\u0442\u0430 \u043d\u0430 \u043e\u0442\u043a\u0440\u044b\u0442\u043e\u043c \u0432\u043e\u0437\u0434\u0443\u0445\u0435 /n</p><p>(\u0441\u0442\u0440\u043e\u0438\u0442\u0435\u043b\u0438, \u0444\u0435\u0440\u043c\u0435\u0440\u044b, \u043a\u0443\u0440\u044c\u0435\u0440\u044b)</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(whatsthis)
        self.checkBox_2.setWhatsThis(QCoreApplication.translate("Widget", u"<html><head/><body><p>\u0420\u0430\u0431\u043e\u0442\u0430 \u043d\u0430 \u043e\u0442\u043a\u0440\u044b\u0442\u043e\u043c \u0432\u043e\u0437\u0434\u0443\u0445\u0435</p><p> (\u0441\u0442\u0440\u043e\u0438\u0442\u0435\u043b\u0438, \u0444\u0435\u0440\u043c\u0435\u0440\u044b, \u043a\u0443\u0440\u044c\u0435\u0440\u044b)</p></body></html>", None))
#endif // QT_CONFIG(whatsthis)
        self.checkBox_8.setText(QCoreApplication.translate("Widget", u"\u041f\u0430\u0446\u0438\u0435\u043d\u0442 \u0441 \u043b\u0438\u0447\u043d\u043e\u0439 \u0438\u0441\u0442\u043e\u0440\u0438\u0435\u0439\n"
"\u043c\u0435\u043b\u0430\u043d\u043e\u043c\u044b \u0432 \u043f\u0440\u043e\u0448\u043b\u043e\u043c", None))
        self.push_backButton_8.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.pushButton_9.setText(QCoreApplication.translate("Widget", u"\u0414\u0430\u043b\u0435\u0435", None))
        self.label_58.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p><span style=\" color:#ffffff;\">\u0410\u043d\u0430\u043c\u043d\u0435\u0437 \u0437\u0430\u0431\u043e\u043b\u0435\u0432\u0430\u043d\u0438\u044f</span></p></body></html>", None))
        self.checkBox_18.setText(QCoreApplication.translate("Widget", u"\u0422\u0435\u043c\u043d\u044b\u0435 \u043f\u044f\u0442\u043d\u0430", None))
        self.checkBox_17.setText(QCoreApplication.translate("Widget", u"  \u0412\u044b\u043f\u0443\u043a\u043b\u044b\u0435 \u0443\u0437\u043b\u044b \u0438\u043b\u0438 \u0431\u0443\u0433\u043e\u0440\u043a\u0438", None))
        self.checkBox_16.setText(QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u043e\u0437\u0440\u0435\u043d\u0438\u0435 \u043d\u0430 \u043f\u043e\u0434\u0442\u0438\u043f \u043c\u0435\u043b\u0430\u043d\u043e\u043c\u044b:\n"
"\u0430\u043a\u0440\u0430\u043b\u044c\u043d\u0430\u044f (\u043d\u0430 \u043f\u043e\u0434\u043e\u0448\u0432\u0435/\u043f\u043e\u0434\u043d\u043e\u0433\u0442\u0435\u0432\u0430\u044f)", None))
        self.checkBox_9.setText(QCoreApplication.translate("Widget", u"\u0423\u0432\u0435\u043b\u0438\u0447\u0435\u043d\u0438\u0435 \u0434\u0438\u0430\u043c\u0435\u0442\u0440\u0430 >20% \u0437\u0430 3 \u043c\u0435\u0441\u044f\u0446\u0430", None))
        self.checkBox_10.setText(QCoreApplication.translate("Widget", u"\u041f\u043e\u044f\u0432\u043b\u0435\u043d\u0438\u0435 \u043d\u043e\u0432\u043e\u0439 \u043d\u0435\u043e\u0434\u043d\u043e\u0440\u043e\u0434\u043d\u043e\u0439 \u043e\u043a\u0440\u0430\u0441\u043a\u0438", None))
        self.checkBox_14.setText(QCoreApplication.translate("Widget", u"\u041d\u043e\u0432\u043e\u043e\u0431\u0440\u0430\u0437\u043e\u0432\u0430\u043d\u0438\u0435 \u043f\u043e\u0441\u043b\u0435 \u043e\u0436\u043e\u0433\u0430/\u0440\u0430\u043d\u0435\u043d\u0438\u044f", None))
        self.checkBox_12.setText(QCoreApplication.translate("Widget", u"\u041d\u043e\u0432\u044b\u0439 \u0441\u0438\u043c\u043f\u0442\u043e\u043c: \u0437\u0443\u0434/\u0431\u043e\u043b\u044c/\u043a\u0440\u043e\u0432\u043e\u0442\u043e\u0447\u0438\u0432\u043e\u0441\u0442\u044c", None))
        self.checkBox_15.setText(QCoreApplication.translate("Widget", u"\u041f\u0430\u0446\u0438\u0435\u043d\u0442 \u0441 \u0445\u0440\u043e\u043d\u0438\u0447\u0435\u0441\u043a\u043e\u0439 \u0440\u0430\u043d\u043a\u043e\u0439 \u0432 \u043c\u0435\u0441\u0442\u0435 \u043d\u0435\u0432\u0443\u0441\u0430", None))
        self.checkBox_11.setText(QCoreApplication.translate("Widget", u"\u0418\u0437\u043c\u0435\u043d\u0435\u043d\u0438\u0435 \u043a\u0440\u0430\u0451\u0432/\u043f\u043e\u044f\u0432\u043b\u0435\u043d\u0438\u0435 \u043d\u0435\u0440\u043e\u0432\u043d\u044b\u0445 \u0433\u0440\u0430\u043d\u0438\u0446", None))
        self.checkBox_13.setText(QCoreApplication.translate("Widget", u"'Ugly duckling' \u2014 \u043e\u0431\u0440\u0430\u0437\u043e\u0432\u0430\u043d\u0438\u0435,\n"
"\u043e\u0442\u043b\u0438\u0447\u0430\u044e\u0449\u0435\u0435\u0441\u044f \u043e\u0442 \u043e\u0441\u0442\u0430\u043b\u044c\u043d\u044b\u0445 \u043d\u0435\u0432\u0443\u0441\u043e\u0432 \u0443 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.push_backButton_18.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.pushButton_12.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label_59.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u0449\u0438\u0439 \u0438\u043d\u0434\u0435\u043a\u0441 TDS = 0.7", None))
        self.label_74.setText("")
        self.label_29.setText(QCoreApplication.translate("Widget", u"\u0410\u043d\u0430\u043b\u0438\u0437 ABCD", None))
        self.textEdit.setHtml(QCoreApplication.translate("Widget", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Ubuntu Sans'; font-size:11pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt;\">\u0414\u043e\u0431\u0440\u043e\u043a\u0430\u0447\u0435\u0441\u0442\u0432\u0435\u043d\u043d\u044b\u0439 \u043c\u0435\u043b\u0430\u043d\u043e\u0446\u0438\u0442\u0430\u0442\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441</span></p></body></html>", None))
        self.label_2.setText(QCoreApplication.translate("Widget", u"\u0410\u043d\u0430\u043b\u0438\u0437 \u0418\u0418", None))
        self.textEdit_2.setHtml(QCoreApplication.translate("Widget", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Ubuntu Sans'; font-size:11pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:20pt;\">\u0414\u043e\u0431\u0440\u043e\u043a\u0430\u0447\u0435\u0441\u0442\u0432\u0435\u043d\u043d\u044b\u0439 \u043c\u0435\u043b\u0430\u043d\u043e\u0446\u0438\u0442\u0430\u0442\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441</span></p></body></html>", None))
        self.label_60.setText(QCoreApplication.translate("Widget", u"\u0420\u0435\u0433\u0438\u0441\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u043a\u0430\u043a", None))
        self.pushButton_11.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441", None))
        self.pushButton_13.setText(QCoreApplication.translate("Widget", u"\u041c\u0435\u043b\u0430\u043d\u043e\u043c\u0430", None))
        self.label_76.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441", None))
        self.checkBox_22.setText(QCoreApplication.translate("Widget", u"\u041a\u043e\u043d\u0433\u0435\u043d\u0438\u0442\u0430\u043b\u044c\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441 \u043c\u0430\u043b\u043e\u0433\u043e \u0440\u0430\u0437\u043c\u0435\u0440\u0430 \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_23.setText(QCoreApplication.translate("Widget", u"\u0413\u0438\u0433\u0430\u043d\u0442\u0441\u043a\u0438\u0439 \u043a\u043e\u043d\u0433\u0435\u043d\u0438\u0442\u0430\u043b\u044c\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441 (\u0431\u043e\u043b\u044c\u0448\u043e\u0439) \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_27.setText(QCoreApplication.translate("Widget", u"\u0421\u043c\u0435\u0448\u0430\u043d\u043d\u044b\u0439/\u0441\u043b\u043e\u0436\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441 \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_32.setText(QCoreApplication.translate("Widget", u"\u0414\u0435\u0440\u043c\u0430\u0442\u043e\u0444\u0438\u0431\u0440\u043e\u043c\u0430 (\u043f\u0441\u0435\u0432\u0434\u043e\u043d\u0435\u0432\u0443\u0441) \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_26.setText(QCoreApplication.translate("Widget", u"\u0413\u043e\u043b\u0443\u0431\u043e\u0439 \u043d\u0435\u0432\u0443\u0441 (\u0433\u043e\u043b\u0443\u0431\u043e\u0439 \u043d\u0435\u0432\u0443\u0441) \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_29.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441 \u0421\u043f\u0438\u0442\u0446\u0430 \u0443 \u0440\u0435\u0431\u0451\u043d\u043a\u0430 (\u044e\u0432\u0435\u043d\u0438\u043b\u044c\u043d\u044b\u0439 \u0441\u043f\u0438\u0442\u0446-\u043d\u0435\u0432\u0443\u0441) \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_28.setText(QCoreApplication.translate("Widget", u"Halo-\u043d\u0435\u0432\u0443\u0441 (\u0441 \u043e\u043a\u0440\u0443\u0436\u0430\u044e\u0449\u0435\u0439 \u0434\u0435\u043f\u0438\u0433\u043c\u0435\u043d\u0442\u0430\u0446\u0438\u0435\u0439) \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_20.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u044b\u0447\u043d\u044b\u0439 \u043f\u043e\u0433\u0440\u0430\u043d\u0438\u0447\u043d\u044b\u0439 (\u043f\u0438\u0433\u043c\u0435\u043d\u0442\u043d\u044b\u0439) \u043d\u0435\u0432\u0443\u0441 \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_21.setText(QCoreApplication.translate("Widget", u"\u043a\u043e\u043c\u0431\u0438\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439 (\u043a\u043e\u043c\u0431\u0438\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u043d\u044b\u0439) \u043d\u0435\u0432\u0443\u0441 \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_24.setText(QCoreApplication.translate("Widget", u"\u0420\u0438\u0434 / \u0421\u043f\u0438\u0442\u0446-\u043f\u043e\u0434\u043e\u0431\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441 (\u0441\u043f\u0438\u0442\u0446-\u0442\u0438\u043f) \u2014 \u043b\u0438\u0446\u043e", None))
        self.push_backButton_19.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.pushButton_15.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label_103.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441", None))
        self.checkBox_43.setText(QCoreApplication.translate("Widget", u"\u0421\u0435\u0431\u043e\u0440\u0435\u0439\u043d\u044b\u0439 \u043a\u0435\u0440\u0430\u0442\u043e\u0437, \u0438\u043c\u0438\u0442\u0438\u0440\u0443\u044e\u0449\u0438\u0439 \u043d\u0435\u0432\u0443\u0441 \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_40.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441 \u0441 \u043a\u0440\u043e\u0432\u043e\u0442\u043e\u0447\u0438\u0432\u043e\u0441\u0442\u044c\u044e \u043f\u0440\u0438 \u043c\u0430\u043b\u0435\u0439\u0448\u0435\u043c \u0432\u043e\u0437\u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0438", None))
        self.checkBox_38.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441 \u0441 \u0445\u0440\u043e\u043d\u0438\u0447\u0435\u0441\u043a\u043e\u0439 \u0442\u0440\u0430\u0432\u043c\u0430\u0442\u0438\u0437\u0430\u0446\u0438\u0435\u0439 (\u043f\u043e\u044f\u0441, \u0440\u0435\u043c\u043d\u0438)", None))
        self.checkBox_41.setText(QCoreApplication.translate("Widget", u"\u0414\u0438\u0441\u043f\u043b\u0430\u0441\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439/\u0430\u0442\u0438\u043f\u0438\u0447\u043d\u044b\u0439 \u043d\u0435\u0432\u0443\u0441 \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_39.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441 spilus (\u043f\u044f\u0442\u043d\u0438\u0441\u0442\u044b\u0439 \u043d\u0435\u0432\u0443\u0441) \u2014 \u043b\u0438\u0446\u043e", None))
        self.checkBox_37.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441 \u0441 \u0432\u043e\u0441\u043f\u0430\u043b\u0435\u043d\u0438\u0435\u043c/\u044d\u0440\u0438\u0442\u0435\u043c\u043e\u0439", None))
        self.checkBox_42.setText(QCoreApplication.translate("Widget", u"\u041d\u0435\u0432\u0443\u0441 \u0441 \u0431\u044b\u0441\u0442\u0440\u044b\u043c \u043f\u044f\u0442\u043d\u0430\u0434\u0446\u0430\u0442\u0438\u043f\u0440\u043e\u0446\u0435\u043d\u0442\u043d\u044b\u043c \u0443\u0432\u0435\u043b\u0438\u0447\u0435\u043d\u0438\u0435\u043c \u0440\u0430\u0437\u043c\u0435\u0440\u0430 \u0437\u0430 2\u20133 \u043c\u0435\u0441\u044f\u0446\u0430", None))
        self.push_backButton_20.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.pushButton_18.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label_4.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f", None))
        self.label_28.setText("")
        self.pushButton_head.setText(QCoreApplication.translate("Widget", u"\u0413\u043e\u043b\u043e\u0432\u0430", None))
        self.Button_neck.setText(QCoreApplication.translate("Widget", u"\u0428\u0435\u044f", None))
        self.Button_chest.setText(QCoreApplication.translate("Widget", u"\u0413\u0440\u0443\u0434\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Button_belly.setText(QCoreApplication.translate("Widget", u"\u0416\u0438\u0432\u043e\u0442", None))
        self.Button_back.setText(QCoreApplication.translate("Widget", u"\u0421\u043f\u0438\u043d\u0430", None))
        self.Box_Skin_folds.setItemText(0, QCoreApplication.translate("Widget", u"\u0421\u043a\u043b\u0430\u0434\u043a\u0430 \u043f\u043e\u0434\u043c\u0430\u043c\u043c\u0430\u0440\u043d\u0430\u044f (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Skin_folds.setItemText(1, QCoreApplication.translate("Widget", u"\u0421\u043a\u043b\u0430\u0434\u043a\u0430 \u043f\u043e\u0434\u043c\u0430\u043c\u043c\u0430\u0440\u043d\u0430\u044f (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Skin_folds.setItemText(2, QCoreApplication.translate("Widget", u"\u0421\u043a\u043b\u0430\u0434\u043a\u0430 \u043f\u043e\u0434\u043c\u044b\u0448\u0435\u0447\u043d\u0430\u044f (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Skin_folds.setItemText(3, QCoreApplication.translate("Widget", u"\u0421\u043a\u043b\u0430\u0434\u043a\u0430 \u043f\u043e\u0434\u043c\u044b\u0448\u0435\u0447\u043d\u0430\u044f (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_Skin_folds.setPlaceholderText(QCoreApplication.translate("Widget", u"                     \u041a\u043e\u0436\u043d\u044b\u0435 \u0441\u043a\u043b\u0430\u0434\u043a\u0438", None))
        self.Box_Clinically.setItemText(0, QCoreApplication.translate("Widget", u"\u0417\u043e\u043d\u044b \u0434\u0430\u0432\u043b\u0435\u043d\u0438\u044f (\u0434\u0435\u043a\u0443\u0431\u0438\u0442\u0430\u043b\u044c\u043d\u044b\u0435 \u0437\u043e\u043d\u044b)", None))
        self.Box_Clinically.setItemText(1, QCoreApplication.translate("Widget", u"\u0417\u043e\u043d\u044b \u0432\u044b\u0441\u043e\u043a\u043e\u0439 \u0438\u043d\u0441\u043e\u043b\u044f\u0446\u0438\u0438", None))
        self.Box_Clinically.setItemText(2, QCoreApplication.translate("Widget", u"\u0417\u043e\u043d\u044b \u0442\u0440\u0435\u043d\u0438\u044f", None))

        self.Box_Clinically.setPlaceholderText(QCoreApplication.translate("Widget", u"   \u041a\u043b\u0438\u043d\u0438\u0447\u0435\u0441\u043a\u0438 \u0437\u043d\u0430\u0447\u0438\u043c\u044b\u0435 \u043e\u0431\u043b\u0430\u0441\u0442\u0438", None))
        self.Box_Children.setItemText(0, QCoreApplication.translate("Widget", u"\u0420\u043e\u0434\u043d\u0438\u0447\u043a\u0438", None))
        self.Box_Children.setItemText(1, QCoreApplication.translate("Widget", u"\u0417\u043e\u043d\u0430 \u043f\u043e\u0434 \u043f\u043e\u0434\u0433\u0443\u0437\u043d\u0438\u043a\u043e\u043c", None))
        self.Box_Children.setItemText(2, QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0437\u0430 \u0443\u0448\u0430\u043c\u0438 \u0443 \u043c\u043b\u0430\u0434\u0435\u043d\u0446\u0435\u0432", None))

        self.Box_Children.setPlaceholderText(QCoreApplication.translate("Widget", u"      \u0414\u0435\u0442\u0441\u043a\u0438\u0435 \u0438 \u0441\u043f\u0435\u0446\u0438\u0430\u043b\u044c\u043d\u044b\u0435 \u0437\u043e\u043d\u044b", None))
        self.Button_upper.setText(QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u0438\u0435 \u043a\u043e\u043d\u0435\u0447\u043d\u043e\u0441\u0442\u0438", None))
        self.Button_lower.setText(QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u0438\u0435 \u043a\u043e\u043d\u0435\u0447\u043d\u043e\u0441\u0442\u0438", None))
        self.Button_Buttocks.setText(QCoreApplication.translate("Widget", u"\u042f\u0433\u043e\u0434\u0438\u0446\u044b \u0438 \u0442\u0430\u0437", None))
        self.push_backButton_3.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_83.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_84.setText("")
        self.label_85.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Button_Epigastric.setText(QCoreApplication.translate("Widget", u"\u042d\u043f\u0438\u0433\u0430\u0441\u0442\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_Hypochondrium.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0440\u0435\u0431\u0435\u0440\u044c\u0435 (\u043b\u0435\u0432\u043e\u0435)", None))
        self.Box_Hypochondrium.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0440\u0435\u0431\u0435\u0440\u044c\u0435 (\u043f\u0440\u0430\u0432\u043e\u0435)", None))

        self.Button_umbilical.setText(QCoreApplication.translate("Widget", u"\u041f\u0443\u043f\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_abdominal.setItemText(0, QCoreApplication.translate("Widget", u"\u0411\u043e\u043a\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0436\u0438\u0432\u043e\u0442\u0430 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_abdominal.setItemText(1, QCoreApplication.translate("Widget", u"\u0411\u043e\u043a\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0436\u0438\u0432\u043e\u0442\u0430 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_abdominal.setPlaceholderText(QCoreApplication.translate("Widget", u"               \u0411\u043e\u043a\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0436\u0438\u0432\u043e\u0442\u0430", None))
        self.Button_hypogastric.setText(QCoreApplication.translate("Widget", u"\u0413\u0438\u043f\u043e\u0433\u0430\u0441\u0442\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_Iliac.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0432\u0437\u0434\u043e\u0448\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Iliac.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0432\u0437\u0434\u043e\u0448\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_Iliac.setPlaceholderText(QCoreApplication.translate("Widget", u"                \u041f\u043e\u0434\u0432\u0437\u0434\u043e\u0448\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_groin.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u0430\u0445\u043e\u0432\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_groin.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u0430\u0445\u043e\u0432\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_groin.setPlaceholderText(QCoreApplication.translate("Widget", u"                     \u041f\u0430\u0445\u043e\u0432\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430", None))
        self.push_backButton_41.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_86.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_87.setText("")
        self.label_88.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Button_Upper.setText(QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u0435-\u0441\u0440\u0435\u0434\u0438\u043d\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0441\u043f\u0438\u043d\u044b", None))
        self.Box_Scapular_2.setItemText(0, QCoreApplication.translate("Widget", u"\u041b\u043e\u043f\u0430\u0442\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Scapular_2.setItemText(1, QCoreApplication.translate("Widget", u"\u041b\u043e\u043f\u0430\u0442\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Button_Lower.setText(QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u0435-\u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u0443\u0447\u0430\u0441\u0442\u043e\u043a \u0441\u043f\u0438\u043d\u044b", None))
        self.Box_Lumbar.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u044f\u0441\u043d\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lumbar.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u044f\u0441\u043d\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_Lumbar.setPlaceholderText(QCoreApplication.translate("Widget", u"                \u041f\u043e\u044f\u0441\u043d\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Button_Sacral.setText(QCoreApplication.translate("Widget", u"\u041a\u0440\u0435\u0441\u0442\u0446\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_Lumbosacral.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u044f\u0441\u043d\u0438\u0447\u043d\u043e-\u043a\u0440\u0435\u0441\u0446\u043e\u0432\u044b\u0439 \u0443\u0433\u043e\u043b (\u043b\u0435\u0432\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430)", None))
        self.Box_Lumbosacral.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u044f\u0441\u043d\u0438\u0447\u043d\u043e-\u043a\u0440\u0435\u0441\u0446\u043e\u0432\u044b\u0439 \u0443\u0433\u043e\u043b (\u043f\u0440\u0430\u0432\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430)", None))

        self.Box_Lumbosacral.setPlaceholderText(QCoreApplication.translate("Widget", u"      \u041f\u043e\u044f\u0441\u043d\u0438\u0447\u043d\u043e-\u043a\u0440\u0435\u0441\u0442\u0446\u043e\u0432\u044b\u0439 \u0443\u0433\u043e\u043b", None))
        self.push_backButton_46.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_89.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_90.setText("")
        self.label_91.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Box_Lob_6.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043b\u0435\u0447\u043e \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)\n"
"", None))
        self.Box_Lob_6.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043b\u0435\u0447\u043e \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob_6.setItemText(2, QCoreApplication.translate("Widget", u"\u041f\u043b\u0435\u0447\u043e \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_6.setItemText(3, QCoreApplication.translate("Widget", u"\u041f\u043b\u0435\u0447\u043e \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.comboBox_10.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u0440\u0435\u0434\u043f\u043b\u0435\u0447\u044c\u0435 \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_10.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u0440\u0435\u0434\u043f\u043b\u0435\u0447\u044c\u0435 \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.comboBox_10.setItemText(2, QCoreApplication.translate("Widget", u"\u041f\u0440\u0435\u0434\u043f\u043b\u0435\u0447\u044c\u0435 \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_10.setItemText(3, QCoreApplication.translate("Widget", u"\u041f\u0440\u0435\u0434\u043f\u043b\u0435\u0447\u044c\u0435 \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.comboBox_10.setPlaceholderText(QCoreApplication.translate("Widget", u"                           \u041f\u0440\u0435\u0434\u043f\u043b\u0435\u0447\u044c\u0435", None))
        self.comboBox_11.setItemText(0, QCoreApplication.translate("Widget", u"\u0422\u044b\u043b \u043a\u0438\u0441\u0442\u0438 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_11.setItemText(1, QCoreApplication.translate("Widget", u"\u0422\u044b\u043b \u043a\u0438\u0441\u0442\u0438 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.comboBox_11.setItemText(2, QCoreApplication.translate("Widget", u"\u041b\u0430\u0434\u043e\u043d\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_11.setItemText(3, QCoreApplication.translate("Widget", u"\u041b\u0430\u0434\u043e\u043d\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.comboBox_11.setItemText(4, QCoreApplication.translate("Widget", u"\u0423\u043a\u0430\u0437\u0430\u0442\u0435\u043b\u044c\u043d\u044b\u0439 \u043f\u0430\u043b\u0435\u0446 \u2013 \u043d\u043e\u0433\u0442. \u043f\u043b\u0430\u0441\u0442\u0438\u043d\u0430 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_11.setItemText(5, QCoreApplication.translate("Widget", u"\u0423\u043a\u0430\u0437\u0430\u0442\u0435\u043b\u044c\u043d\u044b\u0439 \u043f\u0430\u043b\u0435\u0446 \u2013 \u043d\u043e\u0433\u0442. \u043f\u043b\u0430\u0441\u0442\u0438\u043d\u0430 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.comboBox_11.setPlaceholderText(QCoreApplication.translate("Widget", u"                       \u041a\u0438\u0441\u0442\u044c \u0438 \u043f\u0430\u043b\u044c\u0446\u044b", None))
        self.push_backButton_47.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_92.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_93.setText("")
        self.label_94.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Box_Lob_7.setItemText(0, QCoreApplication.translate("Widget", u"\u0411\u0435\u0434\u0440\u043e \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_7.setItemText(1, QCoreApplication.translate("Widget", u"\u0411\u0435\u0434\u0440\u043e \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob_7.setItemText(2, QCoreApplication.translate("Widget", u"\u0411\u0435\u0434\u0440\u043e \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_7.setItemText(3, QCoreApplication.translate("Widget", u"\u0411\u0435\u0434\u0440\u043e \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob_7.setItemText(4, QCoreApplication.translate("Widget", u"\u0411\u0435\u0434\u0440\u043e \u2013 \u043c\u0435\u0434\u0438\u0430\u043b\u044c\u043d\u0430\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_7.setItemText(5, QCoreApplication.translate("Widget", u"\u0411\u0435\u0434\u0440\u043e \u2013 \u043c\u0435\u0434\u0438\u0430\u043b\u044c\u043d\u0430\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_nose_3.setItemText(0, QCoreApplication.translate("Widget", u"\u0413\u043e\u043b\u0435\u043d\u044c \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_nose_3.setItemText(1, QCoreApplication.translate("Widget", u"\u0413\u043e\u043b\u0435\u043d\u044c \u2013 \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_nose_3.setItemText(2, QCoreApplication.translate("Widget", u"\u0413\u043e\u043b\u0435\u043d\u044c \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_nose_3.setItemText(3, QCoreApplication.translate("Widget", u"\u0413\u043e\u043b\u0435\u043d\u044c \u2013 \u0437\u0430\u0434\u043d\u044f\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_nose_3.setPlaceholderText(QCoreApplication.translate("Widget", u"                                     \u0413\u043e\u043b\u0435\u043d\u044c", None))
        self.comboBox_12.setItemText(0, QCoreApplication.translate("Widget", u"\u0422\u044b\u043b \u0441\u0442\u043e\u043f\u044b (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_12.setItemText(1, QCoreApplication.translate("Widget", u"\u0422\u044b\u043b \u0441\u0442\u043e\u043f\u044b (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.comboBox_12.setItemText(2, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u043e\u0448\u0432\u0430 \u0441\u0442\u043e\u043f\u044b (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_12.setItemText(3, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u043e\u0448\u0432\u0430 \u0441\u0442\u043e\u043f\u044b (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.comboBox_12.setPlaceholderText(QCoreApplication.translate("Widget", u"                                      \u0421\u0442\u043e\u043f\u0430", None))
        self.push_backButton_48.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_95.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_96.setText("")
        self.label_97.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Box_Lob_8.setItemText(0, QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u044f\u044f \u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_8.setItemText(1, QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u044f\u044f \u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob_8.setItemText(2, QCoreApplication.translate("Widget", u"\u0421\u0440\u0435\u0434\u043d\u044f\u044f \u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_8.setItemText(3, QCoreApplication.translate("Widget", u"\u0421\u0440\u0435\u0434\u043d\u044f\u044f \u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob_8.setItemText(4, QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u044f\u044f \u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob_8.setItemText(5, QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u044f\u044f \u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_nose_4.setItemText(0, QCoreApplication.translate("Widget", u"\u0413\u0435\u043d\u0438\u0442\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u0436\u0435\u043d\u0441\u043a\u0430\u044f)", None))
        self.Box_nose_4.setItemText(1, QCoreApplication.translate("Widget", u"\u0413\u0435\u043d\u0438\u0442\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043c\u0443\u0436\u0441\u043a\u0430\u044f)", None))

        self.Box_nose_4.setPlaceholderText(QCoreApplication.translate("Widget", u"               \u0413\u0435\u043d\u0438\u0442\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.comboBox_14.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u0430\u0445\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.comboBox_14.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u0430\u0445\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.comboBox_14.setPlaceholderText(QCoreApplication.translate("Widget", u"                   \u041f\u0430\u0445\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.pushButton_38.setText(QCoreApplication.translate("Widget", u"\u041c\u0435\u0436\u044a\u044f\u0433\u043e\u0434\u0438\u0447\u043d\u0430\u044f \u0431\u043e\u0440\u043e\u0437\u0434\u0430", None))
        self.pushButton_40.setText(QCoreApplication.translate("Widget", u"\u041b\u043e\u0431\u043a\u043e\u0432\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.push_backButton_49.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_6.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_8.setText("")
        self.label_7.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Box_Lob.setItemText(0, QCoreApplication.translate("Widget", u"\u041b\u043e\u0431 - \u041c\u0435\u0434\u0438\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c ", None))
        self.Box_Lob.setItemText(1, QCoreApplication.translate("Widget", u"\u041b\u043e\u0431 - \u041b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f) ", None))
        self.Box_Lob.setItemText(2, QCoreApplication.translate("Widget", u"\u041b\u043e\u0431 - \u041b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob.setItemText(3, QCoreApplication.translate("Widget", u"\u041f\u0435\u0440\u0435\u043d\u043e\u0441\u0438\u0446\u0430", None))
        self.Box_Lob.setItemText(4, QCoreApplication.translate("Widget", u"\u041e\u043a\u043e\u043b\u043e\u0433\u043b\u0430\u0437\u043d\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob.setItemText(5, QCoreApplication.translate("Widget", u"\u041e\u043a\u043e\u043b\u043e\u0433\u043b\u0430\u0437\u043d\u0438\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Lob.setItemText(6, QCoreApplication.translate("Widget", u"\u0412\u0438\u0441\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Lob.setItemText(7, QCoreApplication.translate("Widget", u"\u0412\u0438\u0441\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_nose.setItemText(0, QCoreApplication.translate("Widget", u"\u0421\u043f\u0438\u043d\u043a\u0430", None))
        self.Box_nose.setItemText(1, QCoreApplication.translate("Widget", u"\u0411\u043e\u043a\u043e\u0432\u0430\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_nose.setItemText(2, QCoreApplication.translate("Widget", u"\u0411\u043e\u043a\u043e\u0432\u0430\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_nose.setItemText(3, QCoreApplication.translate("Widget", u"\u041a\u043e\u043d\u0447\u0438\u043a", None))
        self.Box_nose.setItemText(4, QCoreApplication.translate("Widget", u"\u041a\u0440\u044b\u043b\u043e (\u043b\u0435\u0432\u0430\u044f \u0441\u0442\u043e\u0440\u043e\u043d\u0430)", None))
        self.Box_nose.setItemText(5, QCoreApplication.translate("Widget", u"\u041a\u0440\u044b\u043b\u043e (\u043f\u0440\u0430\u0432\u0430\u044f \u0441\u0442\u043e\u0440\u043e\u043d\u0430)", None))

        self.Box_nose.setPlaceholderText(QCoreApplication.translate("Widget", u"                                   \u041d\u043e\u0441 ", None))
        self.Box_lip.setItemText(0, QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0443\u0431\u0430 - \u0446\u0435\u043d\u0442\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c", None))
        self.Box_lip.setItemText(1, QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0443\u0431\u0430 - \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_lip.setItemText(2, QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u043d\u044f\u044f \u0433\u0443\u0431\u0430 -  \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_lip.setItemText(3, QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u044f\u044f \u0433\u0443\u0431\u0430 - \u0446\u0435\u043d\u0442\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c", None))
        self.Box_lip.setItemText(4, QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u044f\u044f \u0433\u0443\u0431\u0430 - \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_lip.setItemText(5, QCoreApplication.translate("Widget", u"\u041d\u0438\u0436\u043d\u044f\u044f \u0433\u0443\u0431\u0430 - \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_lip.setPlaceholderText(QCoreApplication.translate("Widget", u"                                  \u0413\u0443\u0431\u0430", None))
        self.Box_Chin.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0431\u043e\u0440\u043e\u0434\u043e\u043a -  \u0446\u0435\u043d\u0442\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c", None))
        self.Box_Chin.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0431\u043e\u0440\u043e\u0434\u043e\u043a -  \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Chin.setItemText(2, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0431\u043e\u0440\u043e\u0434\u043e\u043a -  \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u0447\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_Chin.setPlaceholderText(QCoreApplication.translate("Widget", u"                         \u041f\u043e\u0434\u0431\u043e\u0440\u043e\u0434\u043e\u043a", None))
        self.Box_jaw.setItemText(0, QCoreApplication.translate("Widget", u"\u0423\u0433\u043b\u043e\u0432\u0430\u044f \u0447\u043b\u044e\u0441\u0442\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_jaw.setItemText(1, QCoreApplication.translate("Widget", u"\u0423\u0433\u043b\u043e\u0432\u0430\u044f \u0447\u043b\u044e\u0441\u0442\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_jaw.setPlaceholderText(QCoreApplication.translate("Widget", u"          \u0423\u0433\u043b\u043e\u0432\u0430\u044f \u0447\u0435\u043b\u044e\u0441\u0442\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_ear.setItemText(0, QCoreApplication.translate("Widget", u"\u041d\u0430\u0440\u0443\u0436\u043d\u043e\u0435 \u0443\u0445\u043e - \u0443\u0448\u043d\u0430\u044f \u0440\u0430\u043a\u043e\u0432\u0438\u043d\u0430 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_ear.setItemText(1, QCoreApplication.translate("Widget", u"\u041d\u0430\u0440\u0443\u0436\u043d\u043e\u0435 \u0443\u0445\u043e - \u0443\u0448\u043d\u0430\u044f \u0440\u0430\u043a\u043e\u0432\u0438\u043d\u0430 (\u043b\u0435\u0432\u0430\u044f)", None))

        self.Box_ear.setPlaceholderText(QCoreApplication.translate("Widget", u"                       \u041d\u0430\u0440\u0443\u0436\u043d\u043e\u0435 \u0443\u0445\u043e ", None))
        self.Box_Back_head.setItemText(0, QCoreApplication.translate("Widget", u"\u0417\u0430\u0442\u044b\u043b\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c - \u0446\u0435\u043d\u0442\u0440\u0430\u043b\u044c\u043d\u0430\u044f", None))
        self.Box_Back_head.setItemText(1, QCoreApplication.translate("Widget", u"\u0417\u0430\u0442\u044b\u043b\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c - \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Back_head.setItemText(2, QCoreApplication.translate("Widget", u"\u0417\u0430\u0442\u044b\u043b\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c - \u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_Back_head.setPlaceholderText(QCoreApplication.translate("Widget", u"                  \u0417\u0430\u0442\u044b\u043b\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Button_top_head.setText(QCoreApplication.translate("Widget", u"\u0412\u0435\u0440\u0445\u0443\u0448\u043a\u0430 \u0433\u043e\u043b\u043e\u0432\u044b (\u0442\u0435\u043c\u0435\u043d\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c)", None))
        self.push_backButton_4.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_80.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_81.setText("")
        self.label_82.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Button_anterior.setText(QCoreApplication.translate("Widget", u"\u041f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u0441\u0440\u0435\u0434\u0438\u043d\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u043b\u0435\u0442\u043a\u0438", None))
        self.Box_Thoracic.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u0433\u0440\u0443\u0434\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f \u043f\u0430\u0440\u0430\u0441\u0442\u0435\u0440\u043d\u0430\u043b\u044c\u043d\u0430\u044f)", None))
        self.Box_Thoracic.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u0433\u0440\u0443\u0434\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f \u043f\u0430\u0440\u0430\u0441\u0442\u0435\u0440\u043d\u0430\u043b\u044c\u043d\u0430\u044f)", None))

        self.Box_Quadrant.setItemText(0, QCoreApplication.translate("Widget", u"\u041b\u0435\u0432\u044b\u0439 \u0432\u0435\u0440\u0445\u043d\u0435\u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u0432\u0430\u0434\u0440\u0430\u043d\u0442", None))
        self.Box_Quadrant.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u0440\u0430\u0432\u044b\u0439 \u0432\u0435\u0440\u0445\u043d\u0435\u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u0432\u0430\u0434\u0440\u0430\u043d\u0442", None))
        self.Box_Quadrant.setItemText(2, QCoreApplication.translate("Widget", u"\u041b\u0435\u0432\u044b\u0439 \u043d\u0438\u0436\u043d\u0435\u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u0432\u0430\u0434\u0440\u0430\u043d\u0442", None))
        self.Box_Quadrant.setItemText(3, QCoreApplication.translate("Widget", u"\u041f\u0440\u0430\u0432\u044b\u0439 \u043d\u0438\u0436\u043d\u0435\u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u0432\u0430\u0434\u0440\u0430\u043d\u0442", None))

        self.Box_Quadrant.setPlaceholderText(QCoreApplication.translate("Widget", u"                                             \u041a\u0432\u0430\u0434\u0440\u0430\u043d\u0442", None))
        self.Box_breast.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0433\u0440\u0443\u0434\u043d\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430 (\u043f\u043e\u0434\u043c\u0430\u043c\u043c\u0430\u0440\u043d\u0430\u044f) \u043b\u0435\u0432\u0430\u044f", None))
        self.Box_breast.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0433\u0440\u0443\u0434\u043d\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430 (\u043f\u043e\u0434\u043c\u0430\u043c\u043c\u0430\u0440\u043d\u0430\u044f) \u043f\u0440\u0430\u0432\u0430\u044f", None))
        self.Box_breast.setItemText(2, QCoreApplication.translate("Widget", u"\u041b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c \u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u043b\u0435\u0442\u043a\u0438 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_breast.setItemText(3, QCoreApplication.translate("Widget", u"\u041b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043f\u043e\u0432\u0435\u0440\u0445\u043d\u043e\u0441\u0442\u044c \u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u043b\u0435\u0442\u043a\u0438 (\u043f\u0440\u0430\u0432\u0430\u044f)\n"
"", None))
        self.Box_breast.setItemText(4, QCoreApplication.translate("Widget", u"\u0417\u0430\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u043b\u0435\u0442\u043a\u0438 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_breast.setItemText(5, QCoreApplication.translate("Widget", u"\u0417\u0430\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0433\u0440\u0443\u0434\u043d\u043e\u0439 \u043a\u043b\u0435\u0442\u043a\u0438 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))

        self.Box_breast.setPlaceholderText(QCoreApplication.translate("Widget", u"                                \u041f\u043e\u0434\u0433\u0440\u0443\u0434\u043d\u0430\u044f \u0441\u043a\u043b\u0430\u0434\u043a\u0430", None))
        self.Box_Scapular.setItemText(0, QCoreApplication.translate("Widget", u"\u041b\u043e\u043f\u0430\u0442\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)\n"
"", None))
        self.Box_Scapular.setItemText(1, QCoreApplication.translate("Widget", u"\u041b\u043e\u043f\u0430\u0442\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)\n"
"", None))

        self.Box_Scapular.setPlaceholderText(QCoreApplication.translate("Widget", u"                                \u041b\u043e\u043f\u0430\u0442\u043e\u0447\u043d\u0430\u044f\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Button_Posterior.setText(QCoreApplication.translate("Widget", u"\u0417\u0430\u0434\u043d\u044f\u044f \u0441\u0440\u0435\u0434\u0438\u043d\u043d\u0430\u044f \u0433\u0440\u0443\u0434\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.push_backButton_39.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434 ", None))
        self.label_15.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p>\u0414\u0430\u043d\u043d\u044b\u0435 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:</p></body></html>", None))
        self.label_name.setText(QCoreApplication.translate("Widget", u"\u0414\u0430\u043d\u043d\u044b\u0435 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430: \n"
"\u0424\u0418\u041e: \u041f\u0435\u0442\u0440\u043e\u0432 \u0418\u0432\u0430\u043d \u0418\u0432\u0430\u043d\u043e\u0432\u0438\u0447\n"
"\u0412\u043e\u0437\u0440\u0430\u0441\u0442: 39 \n"
"\u041f\u043e\u043b: \u043c\u0443\u0436\n"
"ID: 1234-250117-002", None))
        self.label_3name.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.label_2name.setText("")
        self.push_backButton_12.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_16.setText("")
        self.label_17.setText("")
        self.pushButton_16.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0441\u043d\u0438\u043c\u043e\u043a ", None))
        self.pushButton_17.setText(QCoreApplication.translate("Widget", u"\u041f\u043e\u0432\u0442\u043e\u0440\u0438\u0442\u044c", None))
        self.label_5.setText(QCoreApplication.translate("Widget", u"\u0414\u0430\u043d\u043d\u044b\u0435 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430 :", None))
        self.label_name2.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p>\u0424\u0418\u041e:</p><p><br/></p></body></html>", None))
        self.label_18.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.label_3name2.setText("")
        self.label_oblast2.setText("")
        self.label_10.setText("")
        self.Button_Analysis_ii.setText(QCoreApplication.translate("Widget", u"\u0410\u043d\u0430\u043b\u0438\u0437 \u0418\u0418", None))
        self.pushButton_21.setText(QCoreApplication.translate("Widget", u"\u0417\u0430\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u0435", None))
        self.push_backButton_17.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_20.setText(QCoreApplication.translate("Widget", u"\u041d\u043e\u0441, \u0438\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435 1", None))
        self.label_19.setText("")
        self.label_77.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_78.setText("")
        self.label_79.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.Button_chin.setText(QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u043f\u043e\u0434\u0431\u043e\u0440\u043e\u0434\u043e\u0447\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c", None))
        self.Box_Submandibular.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0447\u0435\u043b\u044e\u0441\u0442\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Submandibular.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u043e\u0434\u0447\u0435\u043b\u044e\u0441\u0442\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c (\u043f\u0440\u0430\u0432\u0430\u044f)\n"
"", None))

        self.Button_region_neck.setText(QCoreApplication.translate("Widget", u"\u0421\u0440\u0435\u0434\u0438\u043d\u043d\u0430\u044f \u043f\u0435\u0440\u0435\u0434\u043d\u044f\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438", None))
        self.Box_Anterolateral.setItemText(0, QCoreApplication.translate("Widget", u"\u041f\u0435\u0440\u0435\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Anterolateral.setItemText(1, QCoreApplication.translate("Widget", u"\u041f\u0435\u0440\u0435\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Anterolateral.setItemText(2, QCoreApplication.translate("Widget", u"\u0417\u0430\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438 (\u043b\u0435\u0432\u0430\u044f)", None))
        self.Box_Anterolateral.setItemText(3, QCoreApplication.translate("Widget", u"\u0417\u0430\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438 (\u043f\u0440\u0430\u0432\u0430\u044f)", None))
        self.Box_Anterolateral.setItemText(4, QCoreApplication.translate("Widget", u"\u0417\u0430\u0434\u043d\u044f\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438 (\u0432\u043e\u0440\u043e\u0442\u043d\u0438\u043a\u043e\u0432\u0430\u044f / \u0437\u0430\u0442\u044b\u043b\u043e\u0447\u043d\u0430\u044f)", None))

        self.Box_Anterolateral.setPlaceholderText(QCoreApplication.translate("Widget", u"      \u041f\u0435\u0440\u0435\u0434\u043d\u0435\u043b\u0430\u0442\u0435\u0440\u0430\u043b\u044c\u043d\u0430\u044f \u043e\u0431\u043b\u0430\u0441\u0442\u044c \u0448\u0435\u0438", None))
        self.push_backButton_36.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.label_12.setText(QCoreApplication.translate("Widget", u"ABCDE \u0410\u043d\u0430\u043b\u0438\u0437", None))
        self.label_67.setText("")
        self.label_61.setText(QCoreApplication.translate("Widget", u"\u0410\u0441\u0438\u043c\u043c\u0435\u0442\u0440\u0438\u044f A = 0", None))
        self.label_62.setText(QCoreApplication.translate("Widget", u"\u0413\u0440\u0430\u043d\u0438\u0446\u044b B = 0", None))
        self.label_63.setText(QCoreApplication.translate("Widget", u"\u0426\u0432\u0435\u0442 C =  3", None))
        self.label_64.setText(QCoreApplication.translate("Widget", u"\u0414\u0438\u0430\u043c\u0435\u0442\u0440 D = 0", None))
        self.label_66.setText(QCoreApplication.translate("Widget", u"\u042d\u0432\u043e\u043b\u044e\u0446\u0438\u044f E = - 0.8", None))
        self.label_68.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u0449\u0438\u0439 \u0438\u043d\u0434\u0435\u043a\u0441 TDS = 0.7", None))
        self.push_backButton_9.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.pushButton_10.setText(QCoreApplication.translate("Widget", u"\u0410\u043d\u0430\u043b\u0438\u0437 \u0418\u0418", None))
        self.label_65.setText(QCoreApplication.translate("Widget", u"\u0414\u0435\u0440\u043c\u0430\u0442\u043e\u0441\u043a\u043e\u043f\u0438\u0447\u0435\u0441\u043a\u0438\u0435 \u043f\u0440\u0438\u0437\u043d\u0430\u043a\u0438 \u043c\u0435\u043b\u0430\u043d\u043e\u043c\u044b", None))
        self.Box_Prm_2.setText(QCoreApplication.translate("Widget", u"  \u0410\u043d\u0442\u0438\u043f\u0438\u0441\u043d\u0430\u044f \u0441\u0435\u0442\u044c", None))
        self.Box_Prm_3.setText(QCoreApplication.translate("Widget", u"  \u0411\u0435\u043b\u043e-\u0433\u043e\u043b\u0443\u0431\u0430\u044f \"\u0412\u0443\u0430\u043b\u044c\"", None))
        self.Box_Prm_4.setText(QCoreApplication.translate("Widget", u"  \u0421\u0442\u0440\u0443\u043a\u0442\u0443\u0440\u0430 \u0440\u0435\u0433\u0440\u0435\u0441\u0441\u0430", None))
        self.Box_Prm_5.setText(QCoreApplication.translate("Widget", u"  \u0410\u0442\u0438\u043f\u0438\u0447\u043d\u044b\u0435 \u0441\u043e\u0441\u0443\u0434\u044b", None))
        self.Box_Prm_6.setText(QCoreApplication.translate("Widget", u"  \u0410\u0442\u0438\u043f\u0438\u0447\u043d\u044b\u0435 \u043f\u043e\u043b\u043e\u0441\u044b", None))
#if QT_CONFIG(tooltip)
        self.Box_Prm_8.setToolTip(QCoreApplication.translate("Widget", u"<html><head/><body><p><span style=\" font-size:11pt;\">cazcac</span></p><p><span style=\" font-size:11pt;\">asca</span></p><p><span style=\" font-size:11pt;\">ac</span></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.Box_Prm_8.setText(QCoreApplication.translate("Widget", u"  \u0410\u0441\u0441\u0438\u043c\u0435\u0442\u0440\u0438\u0447\u043d\u0430\u044f \u0433\u043e\u043c\u043e\u0433\u0435\u043d\u043d\u0430\u044f \u043f\u0438\u0433\u043c\u0435\u043d\u0442\u0430\u0446\u0438\u044f", None))
#if QT_CONFIG(shortcut)
        self.Box_Prm_8.setShortcut("")
#endif // QT_CONFIG(shortcut)
        self.Box_Prm_7.setText(QCoreApplication.translate("Widget", u"  \u042d\u043a\u0441\u0446\u0435\u043d\u0442\u0440\u0438\u0447\u043d\u0430\u044f \u0433\u043e\u043c\u043e\u0433\u0435\u043d\u043d\u0430\u044f \u043f\u0438\u0433\u043c\u0435\u043d\u0442\u0430\u0446\u0438\u044f", None))
        self.pushButton_3.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label_11.setText(QCoreApplication.translate("Widget", u"\u0422\u0438\u043f \u043c\u0435\u043b\u0430\u043d\u043e\u043c\u044b ", None))
        self.Box_Prm.setText(QCoreApplication.translate("Widget", u"  \u041f\u0420\u041c", None))
        self.Box_Nodulyrn.setText(QCoreApplication.translate("Widget", u"  \u041d\u043e\u0434\u0443\u043b\u044f\u0440\u043d\u0430\u044f", None))
        self.Box_Lentigo.setText(QCoreApplication.translate("Widget", u"  \u041b\u0435\u043d\u0442\u0438\u0433\u043e", None))
        self.Box_Acrolentigo.setText(QCoreApplication.translate("Widget", u"  \u0410\u043a\u0440\u043e\u043b\u0435\u043d\u0442\u0438\u0433\u043e", None))
        self.Box_Subangulyr.setText(QCoreApplication.translate("Widget", u"  \u0421\u0443\u0431\u0430\u043d\u0433\u0443\u043b\u044f\u0440\u043d\u0430\u044f", None))
        self.push_backButton_10.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.pushButton_2.setText(QCoreApplication.translate("Widget", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.label_179.setText(QCoreApplication.translate("Widget", u"\u0414\u0430\u043d\u043d\u044b\u0435 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430: \u0424\u0418\u041e, \u043f\u043e\u043b, \u0432\u043e\u0437\u0440\u0430\u0441\u0442, ID.", None))
        self.label_180.setText(QCoreApplication.translate("Widget", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u043b\u0430\u0441\u0442\u0438 \u043b\u043e\u043a\u0430\u043b\u0438\u0437\u0430\u0446\u0438\u0438", None))
        self.label_181.setText("")
        self.label_182.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.label_14.setText(QCoreApplication.translate("Widget", u"TextLabel", None))
        self.push_backButton_11.setText(QCoreApplication.translate("Widget", u"\u041d\u0430\u0437\u0430\u0434", None))
        self.btn_open_camera.setText(QCoreApplication.translate("Widget", u"\u041e\u0442\u043a\u0440\u044b\u0442\u044c \u043a\u0430\u043c\u0435\u0440\u0443", None))
        self.pushButton_118.setText(QCoreApplication.translate("Widget", u"\u0421\u0434\u0435\u043b\u0430\u0442\u044c \u0441\u043d\u0438\u043c\u043e\u043a", None))
        self.label_24.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p><span style=\" color:#FFFFFF;\">\u0414\u0430\u043d\u043d\u044b\u0435 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:</span></p></body></html>", None))
        self.label_name3.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p>\u0424\u0418\u041e:</p></body></html>", None))
        self.label_21.setText(QCoreApplication.translate("Widget", u"\u041e\u0431\u043b\u0430\u0441\u0442\u044c \u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u044f:", None))
        self.label_22.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p>\u041d\u043e\u0441, \u0438\u0437\u043e\u0431\u0440\u0430\u0436\u0435\u043d\u0438\u0435 1</p><p><br/></p></body></html>", None))
        self.label_13.setText(QCoreApplication.translate("Widget", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435:\n"
"\u041b\u0435\u043d\u0442\u0438\u0433\u043e, \u043d\u0435\u0440\u043e\u0432\u043d\u044b\u0435 \u043a\u0440\u0430\u044f.", None))
        self.label_23.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p><br/></p></body></html>", None))
        self.label_26.setText("")
        self.label_27.setText("")
        self.pushButton.setText(QCoreApplication.translate("Widget", u"\u041d\u043e\u0432\u043e\u0435\n"
"\u0438\u0441\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.PDF_button.setText(QCoreApplication.translate("Widget", u"\u041f\u0440\u043e\u0441\u043c\u043e\u0442\u0440\u0435\u0442\u044c\n"
"\u043f\u0440\u043e\u0442\u043e\u043a\u043e\u043b", None))
        self.button_end_session.setText(QCoreApplication.translate("Widget", u"\u0417\u0430\u0432\u0435\u0440\u0448\u0438\u0442\u044c \n"
"\u0441\u0435\u0430\u043d\u0441", None))
        self.button_setting.setText("")
        self.button_home.setText("")
        self.pushButton_4.setText("")
        self.label_38.setText("")
    # retranslateUi

