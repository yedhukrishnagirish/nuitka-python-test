import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel

class SimpleCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Calculator")
        self.setGeometry(100, 100, 300, 200)
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setFixedHeight(40)
        layout.addWidget(self.display)

        input_layout = QHBoxLayout()
        self.num1 = QLineEdit()
        self.num1.setPlaceholderText("Number 1")
        self.num2 = QLineEdit()
        self.num2.setPlaceholderText("Number 2")
        input_layout.addWidget(self.num1)
        input_layout.addWidget(self.num2)
        layout.addLayout(input_layout)

        btn_layout = QHBoxLayout()
        add_btn = QPushButton("Add (+)")
        add_btn.clicked.connect(self.add_numbers)
        mul_btn = QPushButton("Multiply (×)")
        mul_btn.clicked.connect(self.multiply_numbers)
        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(mul_btn)
        layout.addLayout(btn_layout)

        self.result_label = QLabel("Result: ")
        layout.addWidget(self.result_label)

        self.setLayout(layout)
    
    def add_numbers(self):
        try:
            a = float(self.num1.text())
            b = float(self.num2.text())
            result = a + b
            self.result_label.setText(f"Result: {result}")
        except ValueError:
            self.result_label.setText("Please enter valid numbers!")
    
    def multiply_numbers(self):
        try:
            a = float(self.num1.text())
            b = float(self.num2.text())
            result = a * b
            self.result_label.setText(f"Result: {result}")
        except ValueError:
            self.result_label.setText("Please enter valid numbers!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleCalculator()
    window.show()
    sys.exit(app.exec_())
