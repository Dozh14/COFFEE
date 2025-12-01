from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
import sys
import sqlite3
from PyQt6 import uic


class MyWidget(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('main.ui', self)

        self.coffee()

    def coffee(self):
        con = sqlite3.connect('coffee.sqlite')
        cur = con.cursor()
        res = cur.execute(f"""SELECT * 
                            FROM Coffee""").fetchall()
        self.tableWidget.setRowCount(len(res))
        for i, j in enumerate(res):
            self.tableWidget.setItem(i, 0, QTableWidgetItem(str(j[0])))
            self.tableWidget.setItem(i, 1, QTableWidgetItem(str(j[1])))
            self.tableWidget.setItem(i, 2, QTableWidgetItem(str(j[2])))
            self.tableWidget.setItem(i, 3, QTableWidgetItem(str(j[3])))
            self.tableWidget.setItem(i, 4, QTableWidgetItem(str(j[4])))
            self.tableWidget.setItem(i, 5, QTableWidgetItem(str(j[5])))
            self.tableWidget.setItem(i, 6, QTableWidgetItem(str(j[6])))


def except_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = MyWidget()
    form.show()
    sys.excepthook = except_hook
    sys.exit(app.exec())
