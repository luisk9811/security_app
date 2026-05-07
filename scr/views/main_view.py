from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt6.QtCore import Qt

class MainView(QWidget):
    def __init__(self, controller):
        super().__init__()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)
        
        info_label = QLabel("Security Application\n\nAuthor: Luis Carlos Rodríguez Díaz\nStudent ID: [Ingresa tu ID]")
        info_label.setStyleSheet("font-size: 16px;")
        info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(info_label)
        
        btn_encrypt = QPushButton("Go to Encryption")
        btn_encrypt.setFixedWidth(200)
        btn_encrypt.clicked.connect(lambda: controller.switch_view(1))
        layout.addWidget(btn_encrypt, alignment=Qt.AlignmentFlag.AlignCenter)
        
        btn_decrypt = QPushButton("Go to Decryption")
        btn_decrypt.setFixedWidth(200)
        btn_decrypt.clicked.connect(lambda: controller.switch_view(2))
        layout.addWidget(btn_decrypt, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.setLayout(layout)