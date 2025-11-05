import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel, QTextEdit
)
from PySide6.QtCore import QThread, Signal
from util import add, multiply, subtract, divide, power
class CalcThread(QThread):
    result_ready = Signal(str)

    def __init__(self, a, b, operation):
        super().__init__()
        self.a = a
        self.b = b
        self.operation = operation

    def run(self):
        try:
            if self.operation == "add":
                result = add(self.a, self.b)
            elif self.operation == "multiply":
                result = multiply(self.a, self.b)
            elif self.operation == "subtract":
                result = subtract(self.a, self.b)
            elif self.operation == "divide":
                result = divide(self.a, self.b)
            elif self.operation == "power":
                result = power(self.a, self.b)
            else:
                result = "Unknown operation"
        except Exception as e:
            result = f"Error: {e}"

        self.result_ready.emit(str(result))


class AdvancedCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Advanced Calculator")
        self.setGeometry(100, 100, 400, 300)
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setFixedHeight(40)
        layout.addWidget(self.display)

        # Inputs
        input_layout = QHBoxLayout()
        self.num1 = QLineEdit()
        self.num1.setPlaceholderText("Number 1")
        self.num2 = QLineEdit()
        self.num2.setPlaceholderText("Number 2")
        input_layout.addWidget(self.num1)
        input_layout.addWidget(self.num2)
        layout.addLayout(input_layout)

        # Buttons
        btn_layout = QHBoxLayout()
        ops = [
            ("Add (+)", "add"),
            ("Multiply (×)", "multiply"),
            ("Subtract (-)", "subtract"),
            ("Divide (÷)", "divide"),
            ("Power (^)", "power")
        ]
        for text, op in ops:
            btn = QPushButton(text)
            btn.clicked.connect(lambda checked, operation=op: self.calculate(operation))
            btn_layout.addWidget(btn)
        layout.addLayout(btn_layout)

        # Result and history
        self.result_label = QLabel("Result: ")
        layout.addWidget(self.result_label)

        self.history = QTextEdit()
        self.history.setReadOnly(True)
        layout.addWidget(self.history)

        self.setLayout(layout)

    def calculate(self, operation):
        try:
            a = float(self.num1.text())
            b = float(self.num2.text())
            self.thread = CalcThread(a, b, operation)
            self.thread.result_ready.connect(self.show_result)
            self.thread.start()
        except ValueError:
            self.result_label.setText("Please enter valid numbers!")

    def show_result(self, result):
        self.result_label.setText(f"Result: {result}")
        self.history.append(f"{self.num1.text()} {self.num2.text()} → {result}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdvancedCalculator()
    window.show()
    sys.exit(app.exec())
