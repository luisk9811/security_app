from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPixmap, QFont

class BaseWindow(QWidget):
    def __init__(self, title: str, controller):
        super().__init__()
        self.controller = controller
        
        # Layout principal con márgenes para no tapar el banner inferior
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(40, 40, 40, 120) # Margen inferior amplio
        self.layout.setSpacing(15)
        
        # Estilo de los componentes
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #002b5c; background: transparent;")
        self.layout.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Número de 6 dígitos")
        self.input_field.setFixedWidth(250)
        self.input_field.setFixedHeight(35)
        self.input_field.setStyleSheet("""
            QLineEdit {
                border: 2px solid #002b5c;
                border-radius: 10px;
                padding: 5px;
                font-size: 14px;
                background: white;
                color: #000000;
            }
        """)
        self.layout.addWidget(self.input_field, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.result_label = QLabel("Resultado: ")
        self.result_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #002b5c; background: transparent;")
        self.layout.addWidget(self.result_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Botones con estilo universitario
        button_style = """
            QPushButton {
                background-color: #002b5c;
                color: white;
                border-radius: 12px;
                font-weight: bold;
                font-size: 13px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #004080;
            }
        """
        
        self.action_button = QPushButton("Ejecutar")
        self.action_button.setFixedWidth(180)
        self.action_button.setStyleSheet(button_style)
        self.layout.addWidget(self.action_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.back_button = QPushButton("Volver al Inicio")
        self.back_button.setFixedWidth(180)
        self.back_button.setStyleSheet("""
            QPushButton {
                background-color: #ffcc00;
                color: #002b5c;
                border-radius: 12px;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #e6b800;
            }
        """)
        self.back_button.clicked.connect(lambda: self.controller.switch_view(0))
        self.layout.addWidget(self.back_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.setLayout(self.layout)

    def paintEvent(self, event):
        """Dibuja la imagen de fondo de acción"""
        painter = QPainter(self)
        pixmap = QPixmap("src/assets/bg_action.jpg")
        painter.drawPixmap(self.rect(), pixmap)

    def show_error(self, message: str):
        QMessageBox.critical(self, "Error", message)