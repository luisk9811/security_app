from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QMessageBox
from PyQt6.QtCore import Qt

class BaseWindow(QWidget):
    def __init__(self, title: str, controller):
        super().__init__()
        self.controller = controller
        self.layout = QVBoxLayout()
        self.layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.setSpacing(15)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.layout.addWidget(title_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Enter 6-digit number")
        self.input_field.setMaxLength(6)
        self.input_field.setFixedWidth(200)
        self.input_field.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.input_field, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.result_label = QLabel("Result: ")
        self.result_label.setStyleSheet("font-size: 14px;")
        self.layout.addWidget(self.result_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.action_button = QPushButton("Execute")
        self.action_button.setFixedWidth(150)
        self.layout.addWidget(self.action_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        back_button = QPushButton("Back to Main")
        back_button.setFixedWidth(150)
        back_button.clicked.connect(lambda: self.controller.switch_view(0))
        self.layout.addWidget(back_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.setLayout(self.layout)

    def show_error(self, message: str):
        QMessageBox.critical(self, "Validation Error", message)