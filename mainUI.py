# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainUI.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QHeaderView,
    QLabel, QListWidget, QListWidgetItem, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QTabWidget, QTextBrowser, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 800)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(10, 15, 1260, 700))
        self.LabelTab = QWidget()
        self.LabelTab.setObjectName(u"LabelTab")
        self.labelInfoViewer = QTextBrowser(self.LabelTab)
        self.labelInfoViewer.setObjectName(u"labelInfoViewer")
        self.labelInfoViewer.setGeometry(QRect(8, 490, 640, 110))
        font = QFont()
        font.setPointSize(8)
        self.labelInfoViewer.setFont(font)
        self.labelInfoTreeViewer = QTreeWidget(self.LabelTab)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setText(0, u"1");
        self.labelInfoTreeViewer.setHeaderItem(__qtreewidgetitem)
        self.labelInfoTreeViewer.setObjectName(u"labelInfoTreeViewer")
        self.labelInfoTreeViewer.setGeometry(QRect(8, 0, 930, 480))
        self.verticalLayoutWidget_2 = QWidget(self.LabelTab)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(950, 0, 300, 480))
        self.verticalLabelFileBoxLayout = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLabelFileBoxLayout.setObjectName(u"verticalLabelFileBoxLayout")
        self.verticalLabelFileBoxLayout.setContentsMargins(0, 0, 0, 0)
        self.labelFileListViewer = QListWidget(self.verticalLayoutWidget_2)
        self.labelFileListViewer.setObjectName(u"labelFileListViewer")

        self.verticalLabelFileBoxLayout.addWidget(self.labelFileListViewer)

        self.verticalLabelFileOptionLayout = QVBoxLayout()
        self.verticalLabelFileOptionLayout.setObjectName(u"verticalLabelFileOptionLayout")
        self.labelExtensionLayout = QHBoxLayout()
        self.labelExtensionLayout.setObjectName(u"labelExtensionLayout")
        self.selectedLabelExtensionLabel = QLabel(self.verticalLayoutWidget_2)
        self.selectedLabelExtensionLabel.setObjectName(u"selectedLabelExtensionLabel")
        self.selectedLabelExtensionLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.labelExtensionLayout.addWidget(self.selectedLabelExtensionLabel)

        self.selectedLabelExtensionBox = QComboBox(self.verticalLayoutWidget_2)
        self.selectedLabelExtensionBox.addItem("")
        self.selectedLabelExtensionBox.addItem("")
        self.selectedLabelExtensionBox.addItem("")
        self.selectedLabelExtensionBox.setObjectName(u"selectedLabelExtensionBox")

        self.labelExtensionLayout.addWidget(self.selectedLabelExtensionBox)


        self.verticalLabelFileOptionLayout.addLayout(self.labelExtensionLayout)

        self.labelFormatLayout = QHBoxLayout()
        self.labelFormatLayout.setObjectName(u"labelFormatLayout")
        self.selectedLabelFormatLabel = QLabel(self.verticalLayoutWidget_2)
        self.selectedLabelFormatLabel.setObjectName(u"selectedLabelFormatLabel")
        self.selectedLabelFormatLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.labelFormatLayout.addWidget(self.selectedLabelFormatLabel)

        self.selectedLabelFormatBox = QComboBox(self.verticalLayoutWidget_2)
        self.selectedLabelFormatBox.addItem("")
        self.selectedLabelFormatBox.addItem("")
        self.selectedLabelFormatBox.addItem("")
        self.selectedLabelFormatBox.addItem("")
        self.selectedLabelFormatBox.setObjectName(u"selectedLabelFormatBox")

        self.labelFormatLayout.addWidget(self.selectedLabelFormatBox)


        self.verticalLabelFileOptionLayout.addLayout(self.labelFormatLayout)

        self.loadLabelButton = QPushButton(self.verticalLayoutWidget_2)
        self.loadLabelButton.setObjectName(u"loadLabelButton")

        self.verticalLabelFileOptionLayout.addWidget(self.loadLabelButton)


        self.verticalLabelFileBoxLayout.addLayout(self.verticalLabelFileOptionLayout)

        self.tabWidget.addTab(self.LabelTab, "")
        self.MaskTab = QWidget()
        self.MaskTab.setObjectName(u"MaskTab")
        self.maskInfoViewer = QTextBrowser(self.MaskTab)
        self.maskInfoViewer.setObjectName(u"maskInfoViewer")
        self.maskInfoViewer.setGeometry(QRect(5, 515, 935, 150))
        self.maskInfoViewer.setFont(font)
        self.imageMaskViewer = QLabel(self.MaskTab)
        self.imageMaskViewer.setObjectName(u"imageMaskViewer")
        self.imageMaskViewer.setGeometry(QRect(50, 20, 850, 480))
        self.imageMaskViewer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayoutWidget_3 = QWidget(self.MaskTab)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(950, 0, 300, 480))
        self.verticalImageFileBoxLayout = QVBoxLayout(self.verticalLayoutWidget_3)
        self.verticalImageFileBoxLayout.setObjectName(u"verticalImageFileBoxLayout")
        self.verticalImageFileBoxLayout.setContentsMargins(0, 0, 0, 0)
        self.imageFileListViewer = QListWidget(self.verticalLayoutWidget_3)
        self.imageFileListViewer.setObjectName(u"imageFileListViewer")

        self.verticalImageFileBoxLayout.addWidget(self.imageFileListViewer)

        self.verticalImageFileOptionLayout = QVBoxLayout()
        self.verticalImageFileOptionLayout.setObjectName(u"verticalImageFileOptionLayout")
        self.labelExtensionLayout_2 = QHBoxLayout()
        self.labelExtensionLayout_2.setObjectName(u"labelExtensionLayout_2")
        self.selectedLabelExtensionLabel_2 = QLabel(self.verticalLayoutWidget_3)
        self.selectedLabelExtensionLabel_2.setObjectName(u"selectedLabelExtensionLabel_2")
        self.selectedLabelExtensionLabel_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.labelExtensionLayout_2.addWidget(self.selectedLabelExtensionLabel_2)

        self.selectedLabelExtensionBox_2 = QComboBox(self.verticalLayoutWidget_3)
        self.selectedLabelExtensionBox_2.addItem("")
        self.selectedLabelExtensionBox_2.addItem("")
        self.selectedLabelExtensionBox_2.addItem("")
        self.selectedLabelExtensionBox_2.setObjectName(u"selectedLabelExtensionBox_2")

        self.labelExtensionLayout_2.addWidget(self.selectedLabelExtensionBox_2)


        self.verticalImageFileOptionLayout.addLayout(self.labelExtensionLayout_2)

        self.labelFormatLayout_2 = QHBoxLayout()
        self.labelFormatLayout_2.setObjectName(u"labelFormatLayout_2")
        self.selectedLabelFormatLabel_2 = QLabel(self.verticalLayoutWidget_3)
        self.selectedLabelFormatLabel_2.setObjectName(u"selectedLabelFormatLabel_2")
        self.selectedLabelFormatLabel_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.labelFormatLayout_2.addWidget(self.selectedLabelFormatLabel_2)

        self.selectedLabelFormatBox_2 = QComboBox(self.verticalLayoutWidget_3)
        self.selectedLabelFormatBox_2.addItem("")
        self.selectedLabelFormatBox_2.addItem("")
        self.selectedLabelFormatBox_2.addItem("")
        self.selectedLabelFormatBox_2.addItem("")
        self.selectedLabelFormatBox_2.setObjectName(u"selectedLabelFormatBox_2")

        self.labelFormatLayout_2.addWidget(self.selectedLabelFormatBox_2)


        self.verticalImageFileOptionLayout.addLayout(self.labelFormatLayout_2)

        self.loadImageButton = QPushButton(self.verticalLayoutWidget_3)
        self.loadImageButton.setObjectName(u"loadImageButton")

        self.verticalImageFileOptionLayout.addWidget(self.loadImageButton)


        self.verticalImageFileBoxLayout.addLayout(self.verticalImageFileOptionLayout)

        self.tabWidget.addTab(self.MaskTab, "")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1280, 44))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.labelFileListViewer.itemSelectionChanged.connect(MainWindow.label_selection_changed)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.selectedLabelExtensionLabel.setText(QCoreApplication.translate("MainWindow", u"Label Extension", None))
        self.selectedLabelExtensionBox.setItemText(0, QCoreApplication.translate("MainWindow", u"JSON", None))
        self.selectedLabelExtensionBox.setItemText(1, QCoreApplication.translate("MainWindow", u"XML", None))
        self.selectedLabelExtensionBox.setItemText(2, QCoreApplication.translate("MainWindow", u"TXT", None))

        self.selectedLabelFormatLabel.setText(QCoreApplication.translate("MainWindow", u"Label Format", None))
        self.selectedLabelFormatBox.setItemText(0, QCoreApplication.translate("MainWindow", u"CUSTOM", None))
        self.selectedLabelFormatBox.setItemText(1, QCoreApplication.translate("MainWindow", u"COCO", None))
        self.selectedLabelFormatBox.setItemText(2, QCoreApplication.translate("MainWindow", u"PASCAL", None))
        self.selectedLabelFormatBox.setItemText(3, QCoreApplication.translate("MainWindow", u"YOLO", None))

        self.loadLabelButton.setText(QCoreApplication.translate("MainWindow", u"Load Label", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.LabelTab), QCoreApplication.translate("MainWindow", u"Label Info", None))
        self.imageMaskViewer.setText(QCoreApplication.translate("MainWindow", u"Image", None))
        self.selectedLabelExtensionLabel_2.setText(QCoreApplication.translate("MainWindow", u"Label Extension", None))
        self.selectedLabelExtensionBox_2.setItemText(0, QCoreApplication.translate("MainWindow", u"JSON", None))
        self.selectedLabelExtensionBox_2.setItemText(1, QCoreApplication.translate("MainWindow", u"XML", None))
        self.selectedLabelExtensionBox_2.setItemText(2, QCoreApplication.translate("MainWindow", u"TXT", None))

        self.selectedLabelFormatLabel_2.setText(QCoreApplication.translate("MainWindow", u"Label Format", None))
        self.selectedLabelFormatBox_2.setItemText(0, QCoreApplication.translate("MainWindow", u"CUSTOM", None))
        self.selectedLabelFormatBox_2.setItemText(1, QCoreApplication.translate("MainWindow", u"COCO", None))
        self.selectedLabelFormatBox_2.setItemText(2, QCoreApplication.translate("MainWindow", u"PASCAL", None))
        self.selectedLabelFormatBox_2.setItemText(3, QCoreApplication.translate("MainWindow", u"YOLO", None))

        self.loadImageButton.setText(QCoreApplication.translate("MainWindow", u"Load Image", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.MaskTab), QCoreApplication.translate("MainWindow", u"Mask Info", None))
    # retranslateUi

