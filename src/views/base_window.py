from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPixmap, QFont

class BaseWindow(QWidget):

    def __init__(self, title: str, controller):
        super().__init__()

        # Referencia al controlador principal para gestionar la navegación
        self.controller = controller

        # Configuración principal del layout vertical
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(40, 40, 40, 120)
        self.layout.setSpacing(15)

        # Etiqueta del título principal de la ventana
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet(
            "font-size: 24px; font-weight: bold; color: #002b5c; background: transparent;"
        )
        self.layout.addWidget(self.title_label, alignment=Qt.AlignmentFlag.AlignCenter)

        # Campo de entrada para el número de 6 dígitos
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Número de 6 dígitos")
        self.input_field.setFixedWidth(250)
        self.input_field.setFixedHeight(35)

        # Estilo visual del campo de entrada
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

        # Etiqueta donde se mostrará el resultado de la operación
        self.result_label = QLabel("Resultado: ")
        self.result_label.setStyleSheet(
            "font-size: 16px; font-weight: bold; color: #002b5c; background: transparent;"
        )
        self.layout.addWidget(self.result_label, alignment=Qt.AlignmentFlag.AlignCenter)

        # Estilo reutilizable para botones principales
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

        # Botón encargado de ejecutar la acción principal
        self.action_button = QPushButton("Ejecutar")
        self.action_button.setFixedWidth(180)
        self.action_button.setStyleSheet(button_style)
        self.layout.addWidget(self.action_button, alignment=Qt.AlignmentFlag.AlignCenter)

        # Botón para regresar a la vista principal
        self.back_button = QPushButton("Volver al Inicio")
        self.back_button.setFixedWidth(180)

        # Estilo visual del botón de regreso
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

        # Conecta el botón con la navegación hacia la vista principal
        self.back_button.clicked.connect(lambda: self.controller.switch_view(0))
        self.layout.addWidget(self.back_button, alignment=Qt.AlignmentFlag.AlignCenter)

        # Asigna el layout principal a la ventana
        self.setLayout(self.layout)

    def paintEvent(self, event):
        # Dibuja la imagen de fondo sobre toda la ventana
        painter = QPainter(self)
        pixmap = QPixmap("src/assets/bg_action.jpg")
        painter.drawPixmap(self.rect(), pixmap)

    def show_error(self, message: str):
        # Muestra un cuadro de diálogo con un mensaje de error
        QMessageBox.critical(self, "Error", message)