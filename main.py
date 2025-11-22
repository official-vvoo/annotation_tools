from PySide6.QtGui import QKeyEvent, QPixmap, QImage
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from mainUI import Ui_MainWindow

# from PySide6.QtCore import QDir
import os
import cv2
import json
import numpy as np

# custom
from utils.constants import *
from utils.storage import Storage
from utils.label import Label

def check_path(path, make:bool=False):
    if os.path.exists(path):
        return True
    else:
        if make:
            os.makedirs(path)
            return True
        else:
            False

def mask_bbox(image, boxes):
    h, w, c = image.shape
    for box in boxes:
        xn, yn, wn, hn = [float(x) for x in box[1:]]
        pt1 = (int(xn*w-(wn*w/2)), int(yn*h-(hn*h/2)))
        pt2 = (int(xn*w+(wn*w/2)), int(yn*h+(hn*h/2)))
        # pt1 = (int(xn*w), int(yn*h))
        # pt2 = (int(xn*w+(wn*w)), int(yn*h+(hn*h)))
        image = cv2.rectangle(image, pt1, pt2, color=(255, 0, 0))
        image = cv2.putText(image, box[0], pt1, 2, 3, (255, 0, 0), 2)
    
    return image

class MyApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.main()
        
        self.view_option = None
        self.masks_path = None
        self.label = None
        self.mask_path = None

    def main(self):
        
        # click buttons
        self.loadImageButton.clicked.connect(self.load_images)
        self.loadLabelButton.clicked.connect(self.load_labels)
    

    def load_images(self):
        window = QFileDialog()
        self.imageFileListViewer.clear()
        
        self.images_path = window.getExistingDirectory()
        images = Storage(self.images_path)
        images.load_file_list(ext_list=CONST_LIST_EXT_IMAGE, subdir=True)
        self.images_list = images.get_file_list()
        
        for f in self.images_list:
            self.imageFileListViewer.addItem(f)
        
        print(f"Success to get Image List:{len(self.images_list)}")

    
    def load_labels(self):
        window = QFileDialog()
        
        # reset label File List Viewer
        self.labelFileListViewer.clear()
        
        # get label extension from label extension box
        self.label_ext = CONST_DICT_EXT[self.selectedLabelExtensionBox.currentText()]
        print(f"[Label Info] select label extension: {self.label_ext}")
        
        # get label directory from load label button
        self.labels_path = window.getExistingDirectory()
        labels = Storage(self.labels_path)
        labels.load_file_list(ext_list=[self.label_ext], subdir=True)
        self.labels_list = labels.get_file_list()
        
        for f in self.labels_list:
            self.labelFileListViewer.addItem(f)

        print(f"[Label Info] success to get Label List:{len(self.labels_list)}")
    
    def select_image_masks(self, image_name):
        masks_name = os.path.basename(image_name).replace(os.path.splitext(image_name)[-1], CONST_EXT_MASK)
        self.mask_path = os.path.join(self.masks_path, [x for x in self.mask_list if masks_name in x][0])
        if os.path.exists(self.mask_path) == False:
            print(f"Can't foind mask data: {self.mask_path}")
            self.mask_path = None
            return False
        
        with open(os.path.join(self.mask_path), 'r') as f:
            masks = f.readlines()

        self.maskInfoEdit.setPlainText(''.join(masks))
        masks = [x.split('\n')[0].split(' ') for x in masks]
        
        return masks

    def select_image_labels(self, image_name):
        pass

    def display_image_with_masks(self, image_name, image_masks):
        if self.masks_path:
            self.mask_info = self.select_image_masks(image_name)
            if self.mask_info:
                image_masks = mask_bbox(image_masks, self.mask_info)
            else:
                self.maskInfoEdit.clear()
        height, width, channel = image_masks.shape
        bytesPerLine = 3 * width
        qImg = QImage(image_masks, width, height, bytesPerLine, QImage.Format_RGB888)
        self.imageMaskViewer.setPixmap(QPixmap.fromImage(qImg))# , IMREAD_COLOR)
        self.imageMaskViewer.setScaledContents(True)

    def display_image_with_labels(self, image_name, image_labels):
        if self.label:
            self.label_info = self.select_image_labels(image_name)
            if self.view_option == "bbox":
                image_labels = cv2.rectangle(image_labels, ())
            elif self.view_option == "segmentation":
                image_labels = cv2.polylines(image_labels, self.label_info  )

        height, width, _ = image_labels.shape
        bytesPerLine = 3 * width
        qImg = QImage(image_labels, width, height, bytesPerLine, QImage.Format_RGB888)
        self.imageLabelViewer.setPixmap(QPixmap.fromImage(qImg))
        self.imageLabelViewer.setScaledContents(True)

    def label_selection_changed(self):
        label_name = self.labelFileListViewer.currentItem().text()
        print(f"[Label Info] select label file: {label_name}")

        label = Label(os.path.join(self.labels_path, label_name))
        print(label.label_dict)



    # def image_selection_changed(self):
    #     image_name = self.imageListViewer.currentItem().text()
    #     print(os.path.join(self.images_path, image_name))
    #     image = cv2.imread(os.path.join(self.images_path, image_name))
    #     image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    #     image = cv2.resize(image, (640, int(image.shape[1]*640 / image.shape[0])))
    
        # ## display image in Mask Info tab
        # if self.tabWidget.currentWidget().objectName() == self.MaskTab.objectName():
        #     self.display_image_with_masks(image_name, image)

        # ## display image in Label Info tab
        # if self.tabWidget.currentWidget().objectName() == self.LabelTab.objectName():
        # # self.imageLabelViewer.setPixmap(QPixmap(os.path.join(self.images_path, image_name)))
        #     self.display_image_with_labels(image_name, image)
    
    # press keybaord
    def keyPressEvent(self, e):
        if e.key() == Qt.Key_S:
            text = self.maskInfoEdit.toPlainText()
            if self.mask_path == None:
                print('pass')
            with open(os.path.join(self.mask_path), 'w') as f:
                f.write(text)
            

if __name__ == "__main__":
    app = QApplication()
    win = MyApp()
    win.show()
    app.exec()