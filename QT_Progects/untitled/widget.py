# from reportlab.lib import colors
# from reportlab.platypus import SimpleDocTemplate, Paragraph
# from reportlab.lib.styles import getSampleStyleSheet
# from reportlab.lib.pagesizes import letter

# from PySide6.QtPrintSupport import QPrinter
# from PySide6.QtGui import QPainter, QFont


import sys
import os
#import json
import cv2
#from PySide6 import resources_rc
from PyQt6.QtGui import QImage, QPixmap, QPainter, QPainterPath
from PyQt6.QtCore import QTimer, Qt, QRectF
from PySide6.QtGui import QImage, QPixmap, QPainter, QPainterPath
from PySide6.QtCore import Qt, QRectF
import time

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont  # Для работы с TTF-шрифтами
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor

from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from ui_form import Ui_Widget
import random

from ButtonReader import ButtonReader

from pdf import create_pdf



class Widget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.descriptionEnabled = False
        self.ui = Ui_Widget()
        self.ui.setupUi(self)

##############################      Стартовая страница
        #self.ui.stackedWidget.setCurrentWidget(self.ui._1_login)

##################       кнопки назад
        self.ui.push_backButton_1.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._1_login))
        self.ui.push_backButton_2.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._2_pacient))
        self.ui.push_backButton_3.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._3_1anamnez))
        self.ui.push_backButton_4.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_9.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._8_1anamn_2))
        self.ui.push_backButton_10.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_1regist))
        self.ui.push_backButton_11.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_12.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_17.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._7_result))
        self.ui.push_backButton_36.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_39.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_41.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_46.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_47.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_48.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_49.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.push_backButton_8.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._2_pacient))
        self.ui.push_backButton_18.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._7_result))
        self.ui.push_backButton_19.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_1regist))
        self.ui.push_backButton_20.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_2nevus))

############################################# обычные кнопки
        self.ui.pushButton_6.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._2_pacient))
        self.ui.pushButton_7.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._3_FIO))
        self.ui.Button_save_pacient.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._3_1anamnez))
        self.ui.pushButton_head.clicked.connect(self.get_databaseinfo_head)
        self.ui.pushButton_16.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._8_1anamn_2))
        self.ui.pushButton_21.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9final))
        self.ui.button_setting.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._10_setting))
        self.ui.button_home.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._1_login))
        self.ui.button_doc_notes.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._11_admin))
        self.ui.button_end_session.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._2_pacient))
        #self.ui.Button_description.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_3_AB))
        self.ui.pushButton_2.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9final))
        self.ui.pushButton_10.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_1regist))
        self.ui.pushButton_3.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_fianal))
        self.ui.pushButton_118.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._7_result))
        self.ui.Button_Analysis_ii.clicked.connect(self.set_text)
        self.ui.Button_neck.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_1_neck))
        self.ui.Button_chest.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_2_chest))
        self.ui.Button_belly.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_3_belly))
        self.ui.Button_back.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_4_back))
        self.ui.Button_upper.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_5_upper_limbs))
        self.ui.Button_lower.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_6_lower_extremities))
        self.ui.Button_Buttocks.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_7_Buttocks))
        self.ui.pushButton_9.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._4_Xray))
        self.ui.pushButton_17.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation))
        self.ui.pushButton_12.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_3_AB))
        self.ui.pushButton_13.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui.meltype))
        self.ui.pushButton_11.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_2nevus))
        self.ui.pushButton_15.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9_23nevus))
        self.ui.pushButton_18.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._9final))








        self.ui.PDF_button.clicked.connect(self.save_pdf)



        self.ui.save_Doc_name.clicked.connect(self.data_Doc_save)
        self.ui.delete_button.clicked.connect(self._removeRow)
        self.ui.box_pacient.currentTextChanged.connect(self.update_label_FIO)
        self.ui.box_pacient.currentIndexChanged.connect(self._4_Xray)
        self.ui.box_doc.currentTextChanged.connect(self.update_label_doctor)
        self.ui.Button_save_pacient.clicked.connect(self.update_label_FIO)
        self.ui.pushButton_2.clicked.connect(self.mel_type)
        self.ui.push_backButton_17.clicked.connect(lambda: self.ui.stackedWidget.setCurrentWidget(self.ui._7_result))



############################    комбо боксы для головы
        self.ui.Box_Lob.currentTextChanged.connect(self.Lob)
        self.ui.Box_nose.currentTextChanged.connect(self.nose)
        self.ui.Box_lip.currentTextChanged.connect(self.lip)
        self.ui.Box_Chin.currentTextChanged.connect(self.Chin)
        self.ui.Box_jaw.currentTextChanged.connect(self.jaw)
        self.ui.Box_ear.currentTextChanged.connect(self.ear)
        self.ui.Box_Back_head.currentTextChanged.connect(self.Back_head)
        self.ui.Button_top_head.clicked.connect(self.top_head)
        self.ui.Box_Skin_folds.currentTextChanged.connect(self.Skin_folds)
        self.ui.Box_Children.currentTextChanged.connect(self.Children)
        self.ui.Box_Clinically.currentTextChanged.connect(self.Clinically)

 ############################   комбо боксы для шеи
        self.ui.Box_Submandibular.currentTextChanged.connect(self.Submandibular)
        self.ui.Button_region_neck.clicked.connect(self.region_neck)
        self.ui.Box_Anterolateral.currentTextChanged.connect(self.Anterolateral)

############################   комбо боксы для Груди                                      
        self.ui.Box_Quadrant.currentTextChanged.connect(self.Quadrant)
        self.ui.Box_Scapular.currentTextChanged.connect(self.Scapular)
        self.ui.Box_Thoracic.currentTextChanged.connect(self.Thoracic)
        self.ui.Box_breast.currentTextChanged.connect(self.breast)
        self.ui.Button_Posterior.clicked.connect(self.Posterior)
        self.ui.Button_anterior.clicked.connect(self.anterior)


############################   комбо боксы для Живот
        self.ui.Box_Hypochondrium.currentTextChanged.connect(self.Hypochondrium)
        self.ui.Box_abdominal.currentTextChanged.connect(self.abdominal)
        self.ui.Box_Iliac.currentTextChanged.connect(self.Iliac)
        self.ui.Box_groin.currentTextChanged.connect(self.groin)
        self.ui.Button_Epigastric.clicked.connect(self.Epigastric)
        self.ui.Button_umbilical.clicked.connect(self.umbilical)
        self.ui.Button_hypogastric.clicked.connect(self.hypogastric)


############################   комбо боксы для спина
        self.ui.Box_Scapular_2.currentTextChanged.connect(self.Scapular_2)
        self.ui.Box_Lumbar.currentTextChanged.connect(self.Lumbar)
        self.ui.Box_Lumbosacral.currentTextChanged.connect(self.Lumbosacral)
        self.ui.Button_Upper.clicked.connect(self.Upper)
        self.ui.Button_Lower.clicked.connect(self.Lower)
        self.ui.Button_Sacral.clicked.connect(self.Sacral)




        # Таймер для обновления кадра с камеры
        self.camera = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.ui.btn_open_camera.clicked.connect(self.open_camera)

        self.button_reader = ButtonReader(port="/dev/ttyACM0", callback=self.button_pressed)
        self.button_reader.start()


        self.database = {1:"Максим",
                        2:"Семинюк",
                        3:"Кириллович",
                        4:"27",
                        5:"мужской",
                        6:"27112511"}

        self.loc_data = []


    def save_pdf(self):
        selected_3_1anamnez = []

        if self.ui.checkBox_4.isChecked():
            selected_3_1anamnez.append(self.ui.checkBox_4.text())

        if self.ui.checkBox_7.isChecked():
            selected_3_1anamnez.append(self.ui.checkBox_7.text())

        if self.ui.checkBox_5.isChecked():
            selected_3_1anamnez.append(self.ui.checkBox_5.text())

        if self.ui.checkBox_2.isChecked():
            selected_3_1anamnez.append(self.ui.checkBox_2.text())

        if self.ui.checkBox_6.isChecked():
            selected_3_1anamnez.append(self.ui.checkBox_6.text())

        if self.ui.checkBox_8.isChecked():
            selected_3_1anamnez.append(self.ui.checkBox_8.text())



        # selected_8_1anamn_2 = []

        # if self.ui.checkBox_4.isChecked():
        #     selected_8_1anamn_2.append(self.ui.checkBox_4.text())

        # if self.ui.checkBox_7.isChecked():
        #     selected_8_1anamn_2.append(self.ui.checkBox_7.text())

        # if self.ui.checkBox_5.isChecked():
        #     selected_8_1anamn_2.append(self.ui.checkBox_5.text())

        # if self.ui.checkBox_2.isChecked():
        #     selected_8_1anamn_2.append(self.ui.checkBox_2.text())

        # if self.ui.checkBox_6.isChecked():
        #     selected_8_1anamn_2.append(self.ui.checkBox_6.text())

        # if self.ui.checkBox_8.isChecked():
        #     selected_8_1anamn_2.append(self.ui.checkBox_8.text())

        create_pdf("result.pdf")


    ########################    PDF File
    # def create_pdf(self):
    #     try:
    #         c = Canvas("mel.pdf", pagesize = A4)
    #         pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))
    #         pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', 'DejaVuSans-Bold.ttf'))
    #         # Устанавливаем шрифт и размер
    #         c.setFont("DejaVuSans-Bold", 20)
    #         c.drawString(0.2 * inch, 11.3 * inch, f"ЗАКЛЮЧЕНИЕ")
    #         c.drawString(0.2 * inch, 11 * inch, f"ДЕРМАТОСКОПИЧЕСКОГО")
    #         c.drawString(0.2 * inch, 10.7 * inch, f"ИССЛЕДОВАНИЯ")

    #         # Параметры прямоугольника
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(1 * inch, 10.2 * inch, f"Учреждение здравоохранения \"N-ая поликлиника г.Минск\"")
    #         x, y = 20*mm, 255*mm  # Нижний левый угол
    #         width, height = 200*mm, 10*mm  # Размеры
    #         corner_radius = 5*mm  # Радиус скругления
    #         # Рисуем скруглённый прямоугольник
    #         c.roundRect(
    #             x, y,              # Координаты нижнего левого угла
    #             width, height,     # Ширина и высота
    #             corner_radius,     # Радиус скругления углов
    #             stroke=1,          # Рисовать контур (1=да, 0=нет)
    #             fill=0             # Заливать (1=да, 0=нет)
    #         )

    #         c.setStrokeColor(HexColor('#1239FA'))  # Синий градиент
    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(0.2 * inch, 9.4 * inch, f"ФИО пациента")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(1.8 * inch, 9.4 * inch, f"Старовойтов Кирилл Игоревич")
    #         c.line(1.55 * inch, 9.3 * inch, 4.2 * inch, 9.3 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(0.2 * inch, 9 * inch, f"В динамике")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(2.6 * inch, 9 * inch, f"Нет")
    #         c.line(1.55 * inch, 8.9 * inch, 4.2 * inch, 8.9 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(0.2 * inch, 8 * inch, f"Локализация")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(2.4 * inch, 8 * inch, f"Голова, нос")
    #         c.line(1.55 * inch, 7.9 * inch, 4.2 * inch, 7.9 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(5 * inch, 9.4 * inch, f"Пол")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(6.5 * inch, 9.4 * inch, f"Мужской")
    #         c.line(6.3 * inch, 9.3 * inch, 7.3 * inch, 9.3 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(5 * inch, 9 * inch, f"Возраст")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(6.7 * inch, 9 * inch, f"29")
    #         c.line(6.3 * inch, 8.9 * inch, 7.3 * inch, 8.9 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(5 * inch, 8.4 * inch, f"Количество")
    #         c.drawString(5 * inch, 8.2 * inch, f"исследуемых")
    #         c.drawString(5 * inch, 8 * inch, f"структур")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(6.75 * inch, 8 * inch, f"5")
    #         c.line(6.3 * inch, 7.9 * inch, 7.3 * inch, 7.9 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(5 * inch, 7.6 * inch, f"Отягощенный")
    #         c.drawString(5 * inch, 7.4 * inch, f"анамнзес")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(6.7 * inch, 7.4 * inch, f"нет")
    #         c.line(6.3 * inch, 7.3 * inch, 7.3 * inch, 7.3 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(3.5 * inch, 6.8 * inch, f"Коментарии:")
    #         c.line(3.5 * inch, 6.5 * inch, 8 * inch, 6.5 * inch)  # x1, y1, x2, y2
    #         c.line(3.5 * inch, 6.3 * inch, 8 * inch, 6.3 * inch)  # x1, y1, x2, y2
    #         c.line(3.5 * inch, 6.1 * inch, 8 * inch, 6.1 * inch)  # x1, y1, x2, y2
    #         c.line(3.5 * inch, 5.9 * inch, 8 * inch, 5.9 * inch)  # x1, y1, x2, y2
    #         c.drawString(3.5 * inch, 5.5 * inch, f"Результат автоматического анализа при помощи")
    #         c.drawString(3.5 * inch, 5.3 * inch, f"алгоритма \"Родинка\"")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(3.5 * inch, 5. * inch, f"ПРМ, Необходимо провести дополнительные исследования")
    #         c.line(3.5 * inch, 4.9 * inch, 8 * inch, 4.9 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(3.5 * inch, 4.5 * inch, f"Заключение:")
    #         c.drawImage("/home/user/QT_Progects/untitled/src/images/body_1.png", 20, 350, width=190, height=150)
    #         c.showPage()  ################################# Завершаем текущую страницу

    #         c.setStrokeColor(HexColor('#1239FA'))  #Синий градиент
    #         c.setFont("DejaVuSans-Bold", 16)
    #         c.drawString(3 * inch, 11.3 * inch, f"ФОТОПРОТОКОЛ")
    #         c.drawString(2.9 * inch, 11 * inch, f"ДЕРМАТОСКОПИИ")
    #         c.drawImage("//home/user/QT_Progects/untitled/src/images/unnamed.jpg", 20, 600, width=190, height=150)
    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(1 * inch, 7 * inch, f"Рекомендации")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(0.5 * inch, 6.7 * inch, f"Эксцизионная биопсия ноовообразования с обязательными гистологическим исследованием")
    #         c.line(0.4 * inch, 6.6 * inch, 8 * inch, 6.6 * inch)  # x1, y1, x2, y2

    #         c.drawString(0.5 * inch, 6.3 * inch, f"УЗИ лимфоузлов шеи (3-х зон)")
    #         c.line(0.4 * inch, 6.2 * inch, 8 * inch, 6.2 * inch)  # x1, y1, x2, y2

    #         c.drawString(0.5 * inch, 5.9 * inch, f"Консультация онколога по результатам гистологического исследования")
    #         c.line(0.4 * inch, 5.8 * inch, 8 * inch, 5.8 * inch)  # x1, y1, x2, y2

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(0.8 * inch, 4.7 * inch, f"Должность")
    #         c.drawString(3 * inch, 4.7 * inch, f"М.П., подпись")
    #         c.drawString(5.5 * inch, 4.7 * inch, f"Специалист")
    #         c.setFont("DejaVuSans", 10)
    #         c.drawString(0.6 * inch, 4.4 * inch, f"Врач-онколог-хирург")
    #         c.drawString(5 * inch, 4.4 * inch, f"Старовойтов Кирилл Игоревич")

    #         c.setFont("DejaVuSans-Bold", 10)
    #         c.drawString(0.3 * inch, 2.3 * inch, f"выполнено с помощью")
    #         c.drawString(0.3 * inch, 2 * inch, f"диагностического алгоритмаы\"РОДИНКА\"")
    #         c.save()

    #         QMessageBox.information(self, "Успех", "PDF файл успешно создан!")
    #     except Exception as e:
    #         QMessageBox.critical(self, "Ошибка", f"Не удалось создать PDF: {e}")
            #########   JSON
                # def save_to_json():
                #     global entered_id
                #     if not entered_id:
                #         print("ID не задан. Сохранение невозможно.")
                #         return
                #     # Создаем словарь с данными
                #     dictionary = {
                #         "ID": entered_id,
                #         "Тип меланомы": mel_type_result,
                #         "Неровные границы": uneven_borders_result,
                #         "Пятна разноцветные": spots_result,
                #         "Быстрый рост": fast_result,
                #         "Выпуклые узлы или бугорки": convex_result,
                #         "Темный цвет": dark_color_result,
                #         "Плоские пятна": flat_spots_result,
                #         "Медленный рост":slow_growth_result,
                #         "Темные пятна под ногтем":dark_spots_result,
                #         "Неровные границы ногтя":uneven_nail_borders_result,

                #         "Антипичная сеть":atypical_network_result,
                #         "Бело-голубая <<вуаль>>":blue_white_result,
                #         "Структуры регресса":regression_result,
                #         "Атипичные полосы":atypical_stripes_result,
                #         "Атипичные сосуды":atypical_vessels_result,
                #         "Эксцентричная гомогенная пигментация":eccentric_result,
                #         "Асимметричные пигментные точки и глобулы":asymmetric_result,

                #         "S100":S100_result,
                #         "Melan-A":Melan_result,
                #         "HMB-45":HMB_result,
                #         "Ki-67":Ki_result,
                #         "PD-L1":PD_result,

                #         "S100B":S100B_result,
                #         "LDH":LDH_result,
                #         "IgG":IgG_result,
                #         "VEGF":VEGF_result
                #     }

                #     # Загружаем существующие данные
                #     try:
                #         with open('data.json', 'r', encoding='utf-8') as f:
                #             data = json.load(f)
                #     except (FileNotFoundError, json.JSONDecodeError):
                #         data = []

                #     # Проверяем, существует ли запись с таким ID
                #     for entry in data:
                #         if entry["ID"] == entered_id:
                #             entry.update(dictionary)  # Обновляем существующую запись
                #             break
                #     else:
                #         data.append(dictionary)  # Добавляем новую запись

                #     # Сохраняем обновленные данные обратно в файл
                #     with open('data.json', 'w', encoding='utf-8') as f:
                #         json.dump(data, f, ensure_ascii=False, indent=4)


    ###################      Установка имени в лайблы для головы
    def get_databaseinfo_head(self):
        """
        удалить потом этот ужас
        """
        self.ui.stackedWidget.setCurrentWidget(self.ui._5_head)
        if self.ui.box_pacient.currentText() == "Семинюк М. К.":
            self.ui.label_name.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_name2.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_name3.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_179.setText(f"ФИО: {self.database[2]} {self.database[1]} {self.database[3]};\nВозраст: {self.database[4]};                 Пол: {self.database[5]};\nID: {self.database[6]}")
        self.loc_data.append("Головa/шея,")


    # ############       Установка лайбл для лев руки  (плечо)
    # def L_ShoulderButclicked(self):
    #     self.ui.stackedWidget.setCurrentWidget(self.ui._12_left_hand_confirmation)
    #     self.loc_data.append("плечо")
    #     self.ui.label_163.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.loc_data.clear()

    # ############      Установка лайбл для лев руки  (предплечье)
    # def L_ForearmButclicked(self):
    #     self.ui.stackedWidget.setCurrentWidget(self.ui._12_left_hand_confirmation)
    #     self.loc_data.append("предплечье")
    #     self.ui.label_163.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.loc_data.clear()

    # ############      Установка лайбл для лев руки  (кисть)
    # def L_BrushButclicked(self):
    #     self.ui.stackedWidget.setCurrentWidget(self.ui._12_left_hand_confirmation)
    #     self.loc_data.append("кисть")
    #     self.ui.label_163.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.loc_data.clear()

    # ############      Установка лайбл для лев руки (ладонь)
    # def L_PalmButclicked(self):
    #     self.ui.stackedWidget.setCurrentWidget(self.ui._12_left_hand_confirmation)
    #     self.loc_data.append("ладонь")
    #     self.ui.label_163.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
    #     self.loc_data.clear()

        ##############################################      Установка имени в лайблы для лев руки
    def get_databaseinfo_left_hand(self):
        """
        удалить потом этот ужас
        """
        self.ui.stackedWidget.setCurrentWidget(self.ui._4_1left_hand)
        if self.ui.box_pacient.currentText() == "Семинюк М. К.":
            self.ui.label_name.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_name2.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_name3.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_2.setText(f"ФИО: {self.database[2]} {self.database[1]} {self.database[3]}")
            self.ui.label_159.setText(f"ФИО: {self.database[2]} {self.database[1]} {self.database[3]};\nВозраст: {self.database[4]};                 Пол: {self.database[5]};\nID: {self.database[6]}")
        self.loc_data.append("левая рука,")


        ############       Установка лайбл для прав руки  (плечо)
    def R_ShoulderButclicked(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_right_hand_confirmation)
        self.loc_data.append("плечо")
        self.ui.label_173.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.loc_data.clear()

        ############      Установка лайбл для прав руки  (предплечье)
    def R_ForearmButclicked(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_right_hand_confirmation)
        self.loc_data.append("предплечье")
        self.ui.label_173.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.loc_data.clear()

        ############      Установка лайбл для прав руки  (кисть)
    def R_BrushButclicked(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_right_hand_confirmation)
        self.loc_data.append("кисть")
        self.ui.label_173.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.loc_data.clear()

        ############      Установка лайбл для прав руки (ладонь)
    def R_PalmButclicked(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_right_hand_confirmation)
        self.loc_data.append("ладонь")
        self.ui.label_173.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_2name.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_3name2.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_22.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.ui.label_14.setText(f"{self.loc_data[0]} {self.loc_data[1]}")
        self.loc_data.clear()

        ##############################################      Установка имени в лайблы для прав руки
    def get_databaseinfo_right_hand(self):
        """
        удалить потом этот ужас
        """
        self.ui.stackedWidget.setCurrentWidget(self.ui._4_1right_hand)
        if self.ui.box_pacient.currentText() == "Семинюк М. К.":
            self.ui.label_name.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_name2.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_name3.setText(f"ФИО: {self.database[2]} {self.database[1]}\n {self.database[3]}\nВозраст: {self.database[4]}\nПол: {self.database[5]}\nID: {self.database[6]}")
            self.ui.label_2.setText(f"ФИО: {self.database[2]} {self.database[1]} {self.database[3]}")
            self.ui.label_159.setText(f"ФИО: {self.database[2]} {self.database[1]} {self.database[3]};\nВозраст: {self.database[4]};                 Пол: {self.database[5]};\nID: {self.database[6]}")
        self.loc_data.append("правая рука,")





    def mel_type(self):
        if self.ui.Box_Prm.isChecked()==True:
            self.ui.label_24.setText("ПРМ, Необходимо\n провести дополнительные исследования")

        if self.ui.Box_Nodulyrn.isChecked()==True:
            self.ui.label_24.setText("Нодулярная, Необходимо\n провести дополнительные исследования")

        if self.ui.Box_Lentigo.isChecked()==True:
            self.ui.label_24.setText("Лентиго, Необходимо\n провести дополнительные исследования")

        if self.ui.Box_Acrolentigo.isChecked()==True:
            self.ui.label_24.setText("Акролентиго, Необходимо\n провести дополнительные исследования")

        if self.ui.Box_Subangulyr.isChecked()==True:
            self.ui.label_24.setText("Субангулярная, Необходимо\n провести дополнительные исследования")



    def set_text(self):
        self.ui.label_10.setText("")
        num = random.randint(1,3)
        if num == 1:
            self.ui.label_oblast2.setText("<b>Результаты анализа ИИ :")
            self.ui.label_10.setText("Получены достоверные признаки\n меланомы.")

            self.ui.label_13.setText("<b>Результаты анализа ИИ :")
            self.ui.label_23.setText("Получены достоверные признаки\n меланомы.")
            self.ui.Button_Analysis_ii.setEnabled(True)
            

        elif num == 2:
            self.ui.label_oblast2.setText("<b>Результаты анализа ИИ :")
            self.ui.label_10.setText("Нельзя исключить меланому.")

            self.ui.label_13.setText("<b>Результаты анализа ИИ :")
            self.ui.label_23.setText("Нельзя исключить меланому.")
            self.ui.Button_Analysis_ii.setEnabled(True)
        else:
            self.ui.label_oblast2.setText("<b>Результаты анализа ИИ :")
            self.ui.label_10.setText("Получены достоверные признаки\n доброкачественного пигментного\n новообразования.")

            self.ui.label_13.setText("<b>Результаты анализа ИИ :")
            self.ui.label_oblast2.setText("<b>Результаты анализа ИИ :")
            self.ui.label_23.setText("Получены достоверные признаки\n доброкачественного пигментного\n новообразования..")
            self.ui.Button_Analysis_ii.setEnabled(False)
            self.ui.Button_Analysis_ii.deleteLater()

        #######self.ui.Button_Analysis_ii.deleteLater()


    #     def set_text(self):
    #         self.ui.label_10.setText("")
    #         num = random.randint(1,3)
    #         if num == 1:
    #             self.ui.label_10.setText("<b>Результаты анализа ИИ :\n Получены достоверные признаки\n меланомы.")
    #             self.ui.label_10.setText("Результаты анализа ИИ :\n Получены достоверные признаки\n меланомы.")

    #             self.ui.label_23.setText("Результаты анализа ИИ :\n Получены достоверные признаки\n меланомы.")
    #             self.ui.pushButton_23.setEnabled(True)

    #         elif num == 2:
    #             self.ui.label_10.setText("Результаты анализа ИИ :\n Нельзя исключить меланому.")
    #             self.ui.label_23.setText("Результаты анализа ИИ :\n Нельзя исключить меланому.")
    #             self.ui.pushButton_23.setEnabled(True)
    #         else:
    #             self.ui.label_10.setText("Результаты анализа ИИ :\n Получены достоверные признаки\n пигментного новообразования.")
    #             self.ui.label_23.setText("Результаты анализа ИИ :\n Получены достоверные признаки\n пигментного новообразования.")
    #             self.ui.pushButton_23.setEnabled(False)
    #         self.ui.Button_Analysis_ii.deleteLater()


    def update_label_FIO(self, text):
        """
        self.ui.label_name.setText(self.ui._name_Edit.text())
        self.ui.label_name2.setText(self.ui._name_Edit.text())

        self.ui.label_2name.setText(self.ui._2name_Edit.text())
        self.ui.label_2name2.setText(self.ui._2name_Edit.text())

        self.ui.label_3name.setText(self.ui._3name_Edit.text())
        self.ui.label_3name2.setText(self.ui._3name_Edit.text())

        self.ui.label_age.setText(self.ui.age_Edit.text())
        self.ui.label_age2.setText(self.ui.age_Edit.text())

        self.ui.label_sex.setText(self.ui.sex_Box.currentText())
        self.ui.label_sex2.setText(self.ui.sex_Box.currentText())

        self.ui.label_id.setText(self.ui.ID_Edit.text())
        self.ui.label_id2.setText(self.ui.ID_Edit.text())
        """
        self.ui.label_name.setText(f"ФИО: {self.ui._2name_Edit.text()} {self.ui._name_Edit.text()} {self.ui._3name_Edit.text()}\nВозраст: {self.ui.age_Edit.text()}\nПол: {self.ui.sex_Box.currentText()}\nID: {self.ui.ID_Edit.text()}")
        self.ui.label_name2.setText(f"ФИО: {self.ui._2name_Edit.text()} {self.ui._name_Edit.text()} {self.ui._3name_Edit.text()}\nВозраст: {self.ui.age_Edit.text()}\nПол: {self.ui.sex_Box.currentText()}\nID: {self.ui.ID_Edit.text()}")
        #self.ui.label_21.setText(f"ФИО: {self.ui._2name_Edit.text()} {self.ui._name_Edit.text()} {self.ui._3name_Edit.text()}\nВозраст: {self.ui.age_Edit.text()}\nПол: {self.ui.sex_Box.currentText()}\nID: {self.ui.ID_Edit.text()}")

    def _4_Xray(self):
        self.loc_data.clear()
        self.ui.stackedWidget.setCurrentWidget(self.ui._3_1anamnez)





####################################################################################################              спина
############################        Лопаточная область
    def Scapular_2(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################                  Поясничная область
    def Lumbar(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################              Пояснично-крестцовый угол
    def Lumbosacral(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################              Верхне-срединная область спины
    def Upper(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_Epigastric.text())
        self.ui.label_2name.setText(self.ui.Button_Epigastric.text())
        self.ui.label_3name2.setText(self.ui.Button_Epigastric.text())
        self.ui.label_22.setText(self.ui.Button_Epigastric.text())
        self.ui.label_14.setText(self.ui.Button_Epigastric.text())
        self.loc_data.clear()
############################    Нижне-грудной участок спины
    def Lower(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_umbilical.text())
        self.ui.label_2name.setText(self.ui.Button_umbilical.text())
        self.ui.label_3name2.setText(self.ui.Button_umbilical.text())
        self.ui.label_22.setText(self.ui.Button_umbilical.text())
        self.ui.label_14.setText(self.ui.Button_umbilical.text())
        self.loc_data.clear()
############################    Крестцовая область
    def Sacral(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_hypogastric.text())
        self.ui.label_2name.setText(self.ui.Button_hypogastric.text())
        self.ui.label_3name2.setText(self.ui.Button_hypogastric.text())
        self.ui.label_22.setText(self.ui.Button_hypogastric.text())
        self.ui.label_14.setText(self.ui.Button_hypogastric.text())
        self.loc_data.clear()














####################################################################################################              Живот
############################   Подреберье
    def Hypochondrium(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################                             Боковая область живота
    def abdominal(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################                              Подвздошная область
    def Iliac(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################                                   Паховая складка
    def groin(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
        self.loc_data.clear()

############################              Эпигастральная область
    def Epigastric(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_Epigastric.text())
        self.ui.label_2name.setText(self.ui.Button_Epigastric.text())
        self.ui.label_3name2.setText(self.ui.Button_Epigastric.text())
        self.ui.label_22.setText(self.ui.Button_Epigastric.text())
        self.ui.label_14.setText(self.ui.Button_Epigastric.text())
        self.loc_data.clear()
############################     Пупочная область
    def umbilical(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_umbilical.text())
        self.ui.label_2name.setText(self.ui.Button_umbilical.text())
        self.ui.label_3name2.setText(self.ui.Button_umbilical.text())
        self.ui.label_22.setText(self.ui.Button_umbilical.text())
        self.ui.label_14.setText(self.ui.Button_umbilical.text())
        self.loc_data.clear()
############################    Гипогастральная область
    def hypogastric(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_hypogastric.text())
        self.ui.label_2name.setText(self.ui.Button_hypogastric.text())
        self.ui.label_3name2.setText(self.ui.Button_hypogastric.text())
        self.ui.label_22.setText(self.ui.Button_hypogastric.text())
        self.ui.label_14.setText(self.ui.Button_hypogastric.text())
        self.loc_data.clear()





####################################################################################################              Грудь
############################   Передняя срединная область грудной клетки
    def Quadrant(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################              Грудная область
    def Scapular(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################              Квадрант
    def Thoracic(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
        self.loc_data.clear()
############################            Подгрудная складка
    def breast(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################              Лопаточнаяя область
    def Posterior(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_Posterior.text())
        self.ui.label_2name.setText(self.ui.Button_Posterior.text())
        self.ui.label_3name2.setText(self.ui.Button_Posterior.text())
        self.ui.label_22.setText(self.ui.Button_Posterior.text())
        self.ui.label_14.setText(self.ui.Button_Posterior.text())
        self.loc_data.clear()
############################     Задняя срединная грудная область
    def anterior(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_anterior.text())
        self.ui.label_2name.setText(self.ui.Button_anterior.text())
        self.ui.label_3name2.setText(self.ui.Button_anterior.text())
        self.ui.label_22.setText(self.ui.Button_anterior.text())
        self.ui.label_14.setText(self.ui.Button_anterior.text())
        self.loc_data.clear()





######################################################################                                ГОЛОВА
############################   НОС
    def nose(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   ЛОБ
    def Lob(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   lip
    def lip(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   Chin
    def Chin(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   jaw
    def jaw(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   ear
    def ear(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   Back_head
    def Back_head(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   top_head
    def top_head(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_top_head.text())
        self.ui.label_2name.setText(self.ui.Button_top_head.text())
        self.ui.label_3name2.setText(self.ui.Button_top_head.text())
        self.ui.label_22.setText(self.ui.Button_top_head.text())
        self.ui.label_14.setText(self.ui.Button_top_head.text())
        self.loc_data.clear()


#########################################################################################                                КОЖНЫЕ СКЛАДКИ И ДЕТСКИЕ И СПЕЦ ЗОНЫ
############################                        Кожные складки
    def Skin_folds(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
        self.loc_data.clear()
############################                          Детские и специальные зоны
    def Children(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
        self.loc_data.clear()
############################                           Клинически значимые области
    def Clinically(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
        self.loc_data.clear()




####################################################################################################              ШЕЯ
############################   Подподбородочная область
    def chin(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_chin.text())

        self.ui.label_2name.setText(self.ui.Button_chin.text())
        self.ui.label_3name2.setText(self.ui.Button_chin.text())
        self.ui.label_22.setText(self.ui.Button_chin.text())
        self.ui.label_14.setText(self.ui.Button_chin.text())
        self.loc_data.clear()
############################             Подчелюстная область
    def Submandibular(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")
############################   Срединная передняя область шеи
    def region_neck(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_14.setText(self.ui.Button_region_neck.text())
        self.ui.label_2name.setText(self.ui.Button_region_neck.text())
        self.ui.label_3name2.setText(self.ui.Button_region_neck.text())
        self.ui.label_22.setText(self.ui.Button_region_neck.text())
        self.ui.label_14.setText(self.ui.Button_region_neck.text())
        self.loc_data.clear()
############################         Переднелатеральная область шеи
    def Anterolateral(self, text):
        self.ui.stackedWidget.setCurrentWidget(self.ui._12_head_confirmation)
        self.ui.label_2name.setText(f"{text}")
        self.ui.label_3name2.setText(f"{text}")
        self.ui.label_22.setText(f"{text}")
        self.ui.label_14.setText(f"{text}")

















    def update_label_doctor(self, text):
        self.ui.label_doctor.setText(f"Врач: {text}")


    def data_Doc_save(self):
        name = self.ui._Docname_Edit.text()
        lname = self.ui._2Docname_Edit.text()
        otchestvo = self.ui._3Docname_Edit.text()
        if name and lname and otchestvo  is not None:
            rowCount = self.ui.tableWidget.rowCount()
            self.ui.tableWidget.insertRow(rowCount)
            self.ui.tableWidget.setItem(rowCount,0,QTableWidgetItem(name))
            self.ui.tableWidget.setItem(rowCount,1,QTableWidgetItem(lname))
            self.ui.tableWidget.setItem(rowCount,2,QTableWidgetItem(otchestvo))

            self.ui._Docname_Edit.setText("");
            self.ui._2Docname_Edit.setText("");
            self.ui._3Docname_Edit.setText("");

    def _removeRow(self):
        currow = self.ui.tableWidget.currentRow()
        self.ui.tableWidget.removeRow(currow)

    def back(self):
        pass

    #label_181

    ########################################################### Камера

    def open_camera(self):
        """Открытие камеры"""
        print("Попытка открыть камеру...")

        # Закрыть предыдущую камеру если открыта
        if self.camera is not None and self.camera.isOpened():
            self.camera.release()
            self.timer.stop()


        # Попробовать разные индексы камер
        for camera_index in range(4):
            self.camera = cv2.VideoCapture(camera_index)
            if self.camera.isOpened():
                print(f"Камера {camera_index} успешно открыта")
                # ДОБАВЛЕНО: задержка для инициализации камеры
                time.sleep(1)
                # ДОБАВЛЕНО: проверяем что можем прочитать кадр
                ret, test_frame = self.camera.read()
                if ret:
                    print(f"Тестовый кадр прочитан успешно: {test_frame.shape}")
                    self.timer.start(60)
                    return
                else:
                    print(f"Не удалось открыть камеру {camera_index}")

        print("Не удалось открыть ни одну камеру")
        self.camera = None


#########################################   Для круга в камере
    def circular_pixmap(self, pixmap: QPixmap) -> QPixmap:
        size = min(pixmap.width(), pixmap.height())

        # Центрируем и обрезаем до квадрата
        square = pixmap.copy(
            (pixmap.width() - size) // 2,
            (pixmap.height() - size) // 2,
            size,
            size
        )

        result = QPixmap(size, size)
        result.fill(Qt.GlobalColor.transparent)

        painter = QPainter()
        painter.begin(result)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        path = QPainterPath()
        path.addEllipse(0, 0, size, size)

        painter.setClipPath(path)
        painter.drawPixmap(0, 0, square)
        painter.end()

        return result



    def update_frame(self):
        try:
            if self.camera is None or not self.camera.isOpened():
                print("Камера не открыта в update_frame")
                return

            ret, frame = self.camera.read()
            if not ret or frame is None:
                print("Не удалось прочитать кадр в update_frame")
                return

            rotated_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            rotated_frame = cv2.rotate(rotated_frame, cv2.ROTATE_90_COUNTERCLOCKWISE)

            cv2.ROTATE_90_COUNTERCLOCKWISE # Поворот на 90° против


            h, w, ch = rotated_frame.shape
            bytes_per_line = ch * w

            # ВАЖНО: .copy() чтобы Qt не использовала освобождённый буфер
            qt_image = QImage(rotated_frame.data, w, h, bytes_per_line, QImage.Format_RGB888).copy()
            pixmap = QPixmap.fromImage(qt_image)





            # Масштабируем под QLabel
            pixmap = pixmap.scaled(
                self.ui.label_181.width(),
                self.ui.label_181.height(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            # Закругляем
            pixmap = self.circular_pixmap(pixmap)

            self.ui.label_181.setPixmap(pixmap)

            self.ui.label_181.setStyleSheet("background: transparent;")
            self.ui.label_181.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

            # self.ui.label_181.setPixmap(
            #     pixmap.scaled(
            #         self.ui.label_181.width(),
            #         self.ui.label_181.height(),
            #         Qt.AspectRatioMode.KeepAspectRatio,
            #         Qt.SmoothTransformation
            #     )
            # )








        except Exception as e:
            print(f"Ошибка в update_frame: {e}")


    def stop_camera(self):
        """Останавливает камеру и освобождает ресурсы"""
        if self.timer.isActive():
            self.timer.stop()
            print("Таймер камеры остановлен")

        if self.camera and self.camera.isOpened():
            self.camera.release()
            self.camera = None
            print("Камера освобождена")

########################################################### Кнопка для камеры
    def button_pressed(self, data):
        """Обработчик нажатия физической кнопки"""
        print("=== BUTTON EVENT ===")
        print("RAW DATA:", data, "LEN:", len(data))

        # Проверяем: кнопка нажата?
        if data and data != b'\x00\x00\x00\x00\x00':
            print("Button considered PRESSED. Calling take_photo()")
            self.take_photo()
        else:
            print("Button considered NOT pressed.")







    def take_photo(self):
        print("=== take_photo() START ===")

        try:
            # Проверка камеры
            if self.camera is None:
                print("ERROR: self.camera is None")
                return

            if not self.camera.isOpened():
                print("ERROR: self.camera is NOT OPENED")
                return

            print("Camera is OK, trying to read frame...")

            ret, frame = self.camera.read()
            print("read returned:", ret, "frame is None:", frame is None)

            if not ret or frame is None:
                print("ERROR: Cannot read frame")
                return

            # Папка для фото
            save_dir = os.path.join(os.path.dirname(__file__), "photos")
            os.makedirs(save_dir, exist_ok=True)

            from datetime import datetime
            filename = datetime.now().strftime("photo_%Y%m%d_%H%M%S.jpg")
            filepath = os.path.join(save_dir, filename)

            print("Saving file to:", filepath)

            ok = cv2.imwrite(filepath, frame)
            print("cv2.imwrite result:", ok)

            if not ok:
                print("ERROR: Failed to save photo")
                return

            # Загружаем и показываем фото
            pixmap = QPixmap(filepath).scaled(
                self.ui.label_17.width(),
                self.ui.label_17.height(),
                Qt.AspectRatioMode.KeepAspectRatio
            )
            pixmap = self.circular_pixmap(pixmap)

            self.ui.label_17.setPixmap(pixmap)
            self.ui.label_27.setPixmap(pixmap)
            self.ui.label_67.setPixmap(pixmap)
            #self.ui.label_74.setPixmap(pixmap)



            print("Setting stack page to _7_result")
            self.ui.stackedWidget.setCurrentWidget(self.ui._7_result)

            print("=== take_photo() DONE ===")

        except Exception as e:
            print("EXCEPTION IN take_photo:", e)










    def closeEvent(self, event):
        print("Closing application...")

        try:
            if self.button_reader:
                print("Stopping button reader thread...")
                self.button_reader.running = False
                self.button_reader.join(timeout=1)
        except Exception as e:
            print("Error stopping thread:", e)

        try:
            self.stop_camera()
        except:
            pass

        event.accept()
if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = Widget()
    widget.show()
    sys.exit(app.exec())

