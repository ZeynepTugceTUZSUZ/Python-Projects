import sys
import os
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.uic import loadUi
from PyQt6.QtWidgets import QMessageBox
from PyQt6.QtGui import QIcon

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller için
    except Exception:
        base_path = os.path.abspath(".")  # normal çalıştırma

    return os.path.join(base_path, relative_path)

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        loadUi(resource_path("calculator.ui"), self)

        self.expression = ""

        self.pushButton_0.clicked.connect(lambda: self.add("0"))
        self.pushButton_1.clicked.connect(lambda: self.add("1"))
        self.pushButton_2.clicked.connect(lambda: self.add("2"))
        self.pushButton_3.clicked.connect(lambda: self.add("3"))
        self.pushButton_4.clicked.connect(lambda: self.add("4"))
        self.pushButton_5.clicked.connect(lambda: self.add("5"))
        self.pushButton_6.clicked.connect(lambda: self.add("6"))
        self.pushButton_7.clicked.connect(lambda: self.add("7"))
        self.pushButton_8.clicked.connect(lambda: self.add("8"))
        self.pushButton_9.clicked.connect(lambda: self.add("9"))

        self.addition_button.clicked.connect(lambda: self.add("+"))
        self.multiplication_button.clicked.connect(lambda: self.add("*"))
        self.division_button.clicked.connect(lambda: self.add("/"))
        self.percentage_button.clicked.connect(lambda: self.add("%"))
        self.subtraction_button.clicked.connect(lambda: self.add("-"))
        self.back_button.clicked.connect(self.backspace)
        self.pos_neg_button.clicked.connect(self.toggle_sign)
        self.comma_button.clicked.connect(self.add_comma)
        self.parenthesis_button.clicked.connect(self.add_parenthesis)

        self.cleaner_button.clicked.connect(self.clear)
        self.equal_button.clicked.connect(self.calculate)
        self.history = []
        self.history_button.clicked.connect(self.show_history)

    def add(self, value):
        self.expression += value
        self.Display.setText(self.expression)

    def clear(self):
        self.expression = ""
        self.Display.setText("")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.Display.setText(self.expression)

    def add_comma(self):
        if not self.expression.endswith("."):
            self.expression += "."
            self.Display.setText(self.expression)

    def add_parenthesis(self):
        if self.expression.count("(") > self.expression.count(")"):
            self.expression += ")"
        else:
            self.expression += "("
        self.Display.setText(self.expression)

    def toggle_sign(self):
        if not self.expression:
            self.expression = "(-"
        else:
            self.expression += "(-"

        self.Display.setText(self.expression)

    def show_history(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("İşlem Geçmişi")

        if not self.history:
            msg.setText("Henüz işlem yok.")
        else:
            msg.setText("\n".join(self.history))

        close_button = msg.addButton("Kapat", QMessageBox.ButtonRole.RejectRole)
        clear_button = msg.addButton("Sil", QMessageBox.ButtonRole.DestructiveRole)

        msg.exec()

        if msg.clickedButton() == clear_button:
            self.history.clear()

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.history.append(f"{self.expression} = {result}")
            self.expression = result
            self.Display.setText(result)
        except:
            self.Display.setText("ERROR")
            self.expression = ""


app = QApplication(sys.argv)
window = Calculator()
window.setWindowIcon(QIcon("icon.png"))
window.show()
sys.exit(app.exec())
