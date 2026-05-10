from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPixmap

class MainView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        
        layout = QVBoxLayout()
        # Orden de los márgenes: (Izquierda, Arriba, Derecha, Abajo)
        # 200px arriba obligan al contenido a renderizarse debajo del logo
        layout.setContentsMargins(90, 220, 50, 50) 
        layout.setSpacing(20)
        
        info_label = QLabel("APLICACIÓN DE ESCRITORIO PARA\nCIFRADO Y DESCIFRADO DE DATOS\n\nLuis Carlos Rodríguez Díaz\nMaestría en Inteligencia Artificial\nAplicaciones I")
        info_label.setStyleSheet("""
            color: white; 
            font-size: 18px; 
            font-weight: bold;
            background: transparent;
        """)
        info_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(info_label)
        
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
        
        self.btn_encrypt = QPushButton("CIFRAR DATOS")
        self.btn_encrypt.setFixedWidth(220)
        self.btn_encrypt.setStyleSheet(btn_style)
        self.btn_encrypt.clicked.connect(lambda: controller.switch_view(1))
        layout.addWidget(self.btn_encrypt)
        
        self.btn_decrypt = QPushButton("DESCIFRAR DATOS")
        self.btn_decrypt.setFixedWidth(220)
        self.btn_decrypt.setStyleSheet(btn_style)
        self.btn_decrypt.clicked.connect(lambda: controller.switch_view(2))
        layout.addWidget(self.btn_decrypt)
        
        # Mantenemos solo el stretch inferior para que no se expanda todo hacia abajo
        layout.addStretch() 
        self.setLayout(layout)

    def paintEvent(self, event):
        """Dibuja la imagen de fondo principal (collage)"""
        painter = QPainter(self)
        pixmap = QPixmap("src/assets/bg_main.jpg")
        painter.drawPixmap(self.rect(), pixmap)