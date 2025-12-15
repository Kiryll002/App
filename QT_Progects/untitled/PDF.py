from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont  # Для работы с TTF-шрифтами
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor

from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtWidgets import QTableWidgetItem


########################    PDF File
def create_pdf(self, selected_texts):
    try:
        c = Canvas("mel.pdf", pagesize = A4)
        pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))
        pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', 'DejaVuSans-Bold.ttf'))
        # Устанавливаем шрифт и размер
        c.setFont("DejaVuSans-Bold", 20)
        c.drawString(0.2 * inch, 11.3 * inch, f"ЗАКЛЮЧЕНИЕ")
        c.drawString(0.2 * inch, 11 * inch, f"ДЕРМАТОСКОПИЧЕСКОГО")
        c.drawString(0.2 * inch, 10.7 * inch, f"ИССЛЕДОВАНИЯ")

        # Параметры прямоугольника
        c.setFont("DejaVuSans", 10)
        c.drawString(1 * inch, 10.2 * inch, f"Учреждение здравоохранения \"N-ая поликлиника г.Минск\"")
        x, y = 20*mm, 255*mm  # Нижний левый угол
        width, height = 200*mm, 10*mm  # Размеры
        corner_radius = 5*mm  # Радиус скругления
        # Рисуем скруглённый прямоугольник
        c.roundRect(
            x, y,              # Координаты нижнего левого угла
            width, height,     # Ширина и высота
            corner_radius,     # Радиус скругления углов
            stroke=1,          # Рисовать контур (1=да, 0=нет)
            fill=0             # Заливать (1=да, 0=нет)
        )

        c.setStrokeColor(HexColor('#1239FA'))  # Синий градиент
        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(0.2 * inch, 9.4 * inch, f"ФИО пациента")
        c.setFont("DejaVuSans", 10)
        c.drawString(1.8 * inch, 9.4 * inch, f"Старовойтов Кирилл Игоревич")
        c.line(1.55 * inch, 9.3 * inch, 4.2 * inch, 9.3 * inch)  # x1, y1, x2, y2
        # for text in selected_texts:
                # c.drawString(50, y, f"- {text}")
                # y -= 25

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(0.2 * inch, 9 * inch, f"В динамике")
        c.setFont("DejaVuSans", 10)
        c.drawString(2.6 * inch, 9 * inch, f"Нет")
        c.line(1.55 * inch, 8.9 * inch, 4.2 * inch, 8.9 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(0.2 * inch, 8 * inch, f"Локализация")
        c.setFont("DejaVuSans", 10)
        c.drawString(2.4 * inch, 8 * inch, f"Голова, нос")
        c.line(1.55 * inch, 7.9 * inch, 4.2 * inch, 7.9 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(5 * inch, 9.4 * inch, f"Пол")
        c.setFont("DejaVuSans", 10)
        c.drawString(6.5 * inch, 9.4 * inch, f"Мужской")
        c.line(6.3 * inch, 9.3 * inch, 7.3 * inch, 9.3 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(5 * inch, 9 * inch, f"Возраст")
        c.setFont("DejaVuSans", 10)
        c.drawString(6.7 * inch, 9 * inch, f"29")
        c.line(6.3 * inch, 8.9 * inch, 7.3 * inch, 8.9 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(5 * inch, 8.4 * inch, f"Количество")
        c.drawString(5 * inch, 8.2 * inch, f"исследуемых")
        c.drawString(5 * inch, 8 * inch, f"структур")
        c.setFont("DejaVuSans", 10)
        c.drawString(6.75 * inch, 8 * inch, f"5")
        c.line(6.3 * inch, 7.9 * inch, 7.3 * inch, 7.9 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(5 * inch, 7.6 * inch, f"Отягощенный")
        c.drawString(5 * inch, 7.4 * inch, f"анамнзес")
        c.setFont("DejaVuSans", 10)
        c.drawString(6.7 * inch, 7.4 * inch, f"нет")
        c.line(6.3 * inch, 7.3 * inch, 7.3 * inch, 7.3 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(3.5 * inch, 6.8 * inch, f"Коментарии:")
        c.line(3.5 * inch, 6.5 * inch, 8 * inch, 6.5 * inch)  # x1, y1, x2, y2
        c.line(3.5 * inch, 6.3 * inch, 8 * inch, 6.3 * inch)  # x1, y1, x2, y2
        c.line(3.5 * inch, 6.1 * inch, 8 * inch, 6.1 * inch)  # x1, y1, x2, y2
        c.line(3.5 * inch, 5.9 * inch, 8 * inch, 5.9 * inch)  # x1, y1, x2, y2
        c.drawString(3.5 * inch, 5.5 * inch, f"Результат автоматического анализа при помощи")
        c.drawString(3.5 * inch, 5.3 * inch, f"алгоритма \"Родинка\"")
        c.setFont("DejaVuSans", 10)
        c.drawString(3.5 * inch, 5. * inch, f"ПРМ, Необходимо провести дополнительные исследования")
        c.line(3.5 * inch, 4.9 * inch, 8 * inch, 4.9 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(3.5 * inch, 4.5 * inch, f"Заключение:")
        c.drawImage("/home/user/QT_Progects/untitled/src/images/body_1.png", 20, 350, width=190, height=150)
        c.showPage()  ################################# Завершаем текущую страницу

        c.setStrokeColor(HexColor('#1239FA'))  #Синий градиент
        c.setFont("DejaVuSans-Bold", 16)
        c.drawString(3 * inch, 11.3 * inch, f"ФОТОПРОТОКОЛ")
        c.drawString(2.9 * inch, 11 * inch, f"ДЕРМАТОСКОПИИ")
        c.drawImage("//home/user/QT_Progects/untitled/src/images/unnamed.jpg", 20, 600, width=190, height=150)
        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(1 * inch, 7 * inch, f"Рекомендации")
        c.setFont("DejaVuSans", 10)
        c.drawString(0.5 * inch, 6.7 * inch, f"Эксцизионная биопсия ноовообразования с обязательными гистологическим исследованием")
        c.line(0.4 * inch, 6.6 * inch, 8 * inch, 6.6 * inch)  # x1, y1, x2, y2

        c.drawString(0.5 * inch, 6.3 * inch, f"УЗИ лимфоузлов шеи (3-х зон)")
        c.line(0.4 * inch, 6.2 * inch, 8 * inch, 6.2 * inch)  # x1, y1, x2, y2

        c.drawString(0.5 * inch, 5.9 * inch, f"Консультация онколога по результатам гистологического исследования")
        c.line(0.4 * inch, 5.8 * inch, 8 * inch, 5.8 * inch)  # x1, y1, x2, y2

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(0.8 * inch, 4.7 * inch, f"Должность")
        c.drawString(3 * inch, 4.7 * inch, f"М.П., подпись")
        c.drawString(5.5 * inch, 4.7 * inch, f"Специалист")
        c.setFont("DejaVuSans", 10)
        c.drawString(0.6 * inch, 4.4 * inch, f"Врач-онколог-хирург")
        c.drawString(5 * inch, 4.4 * inch, f"Старовойтов Кирилл Игоревич")

        c.setFont("DejaVuSans-Bold", 10)
        c.drawString(0.3 * inch, 2.3 * inch, f"выполнено с помощью")
        c.drawString(0.3 * inch, 2 * inch, f"диагностического алгоритмаы\"РОДИНКА\"")
        c.save()

        QMessageBox.information(self, "Успех", "PDF файл успешно создан!")
    except Exception as e:
        QMessageBox.critical(self, "Ошибка", f"Не удалось создать PDF: {e}")

