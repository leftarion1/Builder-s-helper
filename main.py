import csv

from PyQt5 import QtCore, QtWidgets
from PyQt5.QtWidgets import QMainWindow, QHBoxLayout
from loguru import logger
import tkinter.messagebox



class Room:
    def __init__(self, name, length, width, height):
        self.name = name
        self.length = length
        self.width = width
        self.height = height

    def calculate_wall_area(self):
        logger.success("Площадь стен посчитана")
        return ((self.length * self.height) + (self.width * self.height)) * 2

    def calculate_ceiling_area(self):
        logger.success("Площадь потолка посчитана")
        return self.length * self.width

    def calculate_floor_area(self):
        logger.success("Площадь пола посчитана")
        return self.length * self.width


class Apartment:
    def __init__(self):
        self.rooms = []
        self.total_wall_area = 0
        self.total_ceiling_area = 0
        self.total_floor_area = 0

    def add_room(self, room):
        self.rooms.append(room)
        self.total_wall_area += room.calculate_wall_area()
        self.total_ceiling_area += room.calculate_ceiling_area()
        self.total_floor_area += room.calculate_floor_area()
        logger.success("Комната добавлена")

    def calculate_total_cost(self, wall_cost, ceiling_cost, floor_cost):
        total_cost = (self.total_wall_area * wall_cost +
                      self.total_ceiling_area * ceiling_cost +
                      self.total_floor_area * floor_cost)
        logger.success(f"Результат посчитан total_cost = {total_cost}")
        return total_cost


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setObjectName("MainWindow")
        self.resize(546, 321)
        self.layout = QHBoxLayout()
        self.centralwidget = QtWidgets.QWidget(self)
        self.centralwidget.setObjectName("centralwidget")
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(0, 190, 201, 81))
        self.pushButton.setObjectName("добавить комнату")
        self.pushButton.setText("Добавить комнату")
        self.pushButton.clicked.connect(self.room)
        self.pushButton1 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton1.setGeometry(QtCore.QRect(200, 190, 201, 81))
        self.pushButton1.setObjectName("завершить")
        self.pushButton1.setText("Завершить")
        self.pushButton1.clicked.connect(self.zaver)
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(30, 20, 100, 151))
        self.lineEdit.setObjectName("название")
        self.lineEdit.setPlaceholderText("Введите название комнаты")
        self.lineEdit.adjustSize()
        self.lineEdit.textChanged.connect(self.name)
        self.layout.addWidget(self.lineEdit)
        self.lineEdit1 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit1.setGeometry(QtCore.QRect(30, 40, 100, 151))
        self.lineEdit1.setObjectName("длина")
        self.lineEdit1.setPlaceholderText("Введите длину")
        self.lineEdit1.adjustSize()
        self.lineEdit1.textChanged.connect(self.length)
        self.layout.addWidget(self.lineEdit1)
        self.lineEdit2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit2.setGeometry(QtCore.QRect(30, 60, 100, 151))
        self.lineEdit2.setObjectName("ширина")
        self.lineEdit2.setPlaceholderText("Введите ширину")
        self.lineEdit2.adjustSize()
        self.lineEdit2.textChanged.connect(self.widthh)
        self.layout.addWidget(self.lineEdit2)
        self.lineEdit3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit3.setGeometry(QtCore.QRect(30, 80, 100, 151))
        self.lineEdit3.setObjectName("высота")
        self.lineEdit3.setPlaceholderText("Введите высоту")
        self.lineEdit3.adjustSize()
        self.lineEdit3.textChanged.connect(self.heightt)
        self.layout.addWidget(self.lineEdit3)
        self.lineEdit4 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit4.setGeometry(QtCore.QRect(30, 100, 100, 151))
        self.lineEdit4.setObjectName("обои")
        self.lineEdit4.setPlaceholderText("стоимость обоев")
        self.lineEdit4.adjustSize()
        self.lineEdit4.textChanged.connect(self.oboi)
        self.layout.addWidget(self.lineEdit4)
        self.lineEdit5 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit5.setGeometry(QtCore.QRect(30, 120, 100, 151))
        self.lineEdit5.setObjectName("пол")
        self.lineEdit5.setPlaceholderText("стоимость пола")
        self.lineEdit5.adjustSize()
        self.lineEdit5.textChanged.connect(self.pol)
        self.layout.addWidget(self.lineEdit5)
        self.lineEdit6 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit6.setGeometry(QtCore.QRect(30, 140, 100, 151))
        self.lineEdit6.setObjectName("пол")
        self.lineEdit6.setPlaceholderText("стоимость потолка")
        self.lineEdit6.adjustSize()
        self.lineEdit6.textChanged.connect(self.potolok)
        self.layout.addWidget(self.lineEdit6)
        self.setCentralWidget(self.centralwidget)
        self.setLayout(self.layout)
        self.show()

    def room(self):
        text = self.lineEdit.text()
        text1 = self.lineEdit1.text()
        text2 = self.lineEdit2.text()
        text3 = self.lineEdit3.text()
        text4 = self.lineEdit4.text()
        text5 = self.lineEdit5.text()
        text6 = self.lineEdit6.text()
        texts = [text, text1, text2, text3, text4, text5, text6]
        print(texts)
        if text == "" or text1 == "" or text2 == "" or text3 == "" or text4 == "" or text5 == "" or text6 == "":
            pass
        else:
            global apartment
            room = Room(text, int(text1), int(text2), int(text3))
            apartment.add_room(room)
            self.lineEdit.clear()
            self.lineEdit1.clear()
            self.lineEdit2.clear()
            self.lineEdit3.clear()

    def zaver(self):
        print(1)
        global apartment
        print(apartment.rooms)
        try:
            print(2)
            text4 = int(self.lineEdit4.text())
            print(2)
            text5 = int(self.lineEdit5.text())
            print(2)
            text6 = int(self.lineEdit6.text())
            print(2)
            total_cost = apartment.calculate_total_cost(text4, text5, text6)
            print(2)

            with open('results.csv', mode='a', newline='') as file:
                logger.info("Открыт файл results.csv")
                writer = csv.writer(file, delimiter=';')
                writer.writerow(["Комната", "Площадь стен", "Площадь потолка", "Площадь пола"])
                for room in apartment.rooms:
                    writer.writerow(
                        [room.name, room.calculate_wall_area(), room.calculate_floor_area(),
                         room.calculate_ceiling_area()])
                writer.writerow(
                    ["Итого", apartment.total_wall_area, apartment.total_ceiling_area, apartment.total_floor_area])
                writer.writerow(
                    ["Стоимость работ", text4 * apartment.total_wall_area,
                     text5 * apartment.total_ceiling_area,
                     text6 * apartment.total_floor_area])
                writer.writerow(["Общая стоимость работ", total_cost])
            return True
        except ValueError:
            tkinter.messagebox.showwarning("Вы ввели неправильные значения")


@logger.catch
def main():
    logger.remove()
    logger.add("app.log")
    logger.debug("Программа инициализирована")

    apartment = Apartment()

    while True:
        name = input("Введите название комнаты (или 'завершить' для завершения): ")
        if name.lower() == 'завершить':
            break
        logger.info(f"Пользователь ввёл данные name = {name}")

        try:
            length = float(input("Введите длину комнаты в метрах: "))
            logger.info(f"Пользователь ввёл данные length = {length}")
            width = float(input("Введите ширину комнаты в метрах: "))
            logger.info(f"Пользователь ввёл данные width = {width}")
            height = float(input("Введите высоту потолка в метрах: "))
            logger.info(f"Пользователь ввёл данные height = {height}")
        except ValueError:
            logger.error("Неверный формат данных. Пожалуйста, введите числа.")
            continue

        room = Room(name, length, width, height)
        apartment.add_room(room)

    wall_cost = float(input("Введите стоимость обоев за квадратный метр: "))
    logger.info(f"Пользователь ввёл данные wall_cost = {wall_cost}")
    ceiling_cost = float(input("Введите стоимость натяжки потолков за квадратный метр: "))
    logger.info(f"Пользователь ввёл данные ceiling_cost = {ceiling_cost}")
    floor_cost = float(input("Введите стоимость покрытия пола за квадратный метр: "))
    logger.info(f"Пользователь ввёл данные floor_cost = {floor_cost}")

    total_cost = apartment.calculate_total_cost(wall_cost, ceiling_cost, floor_cost)

    with open('results.csv', mode='a', newline='') as file:
        logger.info("Открыт файл results.csv")
        writer = csv.writer(file, delimiter=';')
        writer.writerow(["Комната", "Площадь стен", "Площадь потолка", "Площадь пола"])
        for room in apartment.rooms:
            writer.writerow(
                [room.name, room.calculate_wall_area(), room.calculate_floor_area(), room.calculate_ceiling_area()])
        writer.writerow(
            ["Итого", apartment.total_wall_area, apartment.total_ceiling_area, apartment.total_floor_area])
        writer.writerow(
            ["Стоимость работ", wall_cost * apartment.total_wall_area, ceiling_cost * apartment.total_ceiling_area,
             floor_cost * apartment.total_floor_area])
        writer.writerow(["Общая стоимость работ", total_cost])
    return True


if __name__ == "__main__":
    import sys

    apartment = Apartment()

    app = QtWidgets.QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())