from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPixmap

class MainView(QWidget):

    def __init__(self, controller):
        super().__init__()

        # Referencia al controlador principal
        self.controller = controller

        # Configuración del layout principal
        layout = QVBoxLayout()
        layout.setContentsMargins(90, 220, 50, 50)
        layout.setSpacing(20)

        # Etiqueta con la información principal de la aplicación
        info_label = QLabel(
            "APLICACIÓN DE ESCRITORIO PARA\n"
            "CIFRADO Y DESCIFRADO DE DATOS\n\n"
            "Luis Carlos Rodríguez Díaz\n"
            "Maestría en Inteligencia Artificial\n"
            "Aplicaciones I"
        )

        info_label.setStyleSheet("""
            color: white; 
            font-size: 18px; 
            font-weight: bold;
            background: transparent;
        """)

        info_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(info_label)

        # Estilo reutilizable para los botones principales
        btn_style = """
            QPushButton {
                background-color: #ffcc00;
                color: #002b5c;
                border-radius: 15px;
                font-weight: bold;
                font-size: 14px;
                padding: 12px;
            }
            QPushButton:hover {
                background-color: #ffd633;
            }
        """

        # Botón para acceder a la vista de cifrado
        self.btn_encrypt = QPushButton("CIFRAR DATOS")
        self.btn_encrypt.setFixedWidth(220)
        self.btn_encrypt.setStyleSheet(btn_style)
        self.btn_encrypt.clicked.connect(lambda: controller.switch_view(1))
        layout.addWidget(self.btn_encrypt)

        # Botón para acceder a la vista de descifrado
        self.btn_decrypt = QPushButton("DESCIFRAR DATOS")
        self.btn_decrypt.setFixedWidth(220)
        self.btn_decrypt.setStyleSheet(btn_style)
        self.btn_decrypt.clicked.connect(lambda: controller.switch_view(2))
        layout.addWidget(self.btn_decrypt)

        # Espacio flexible para mejorar la distribución visual
        layout.addStretch()

        self.setLayout(layout)

    def paintEvent(self, event):
        # Dibuja la imagen de fondo principal
        painter = QPainter(self)
        pixmap = QPixmap("src/assets/bg_main.jpg")
        painter.drawPixmap(self.rect(), pixmap)