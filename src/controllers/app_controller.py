from PyQt6.QtWidgets import QMainWindow, QStackedWidget
from views.main_view import MainView
from views.encrypt_view import EncryptView
from views.decrypt_view import DecryptView

class AppController(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Transmisión de Datos Segura - La Salle")
        self.setFixedSize(960, 540)
        
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Registro de las vistas principales de la aplicación
        self.stacked_widget.addWidget(MainView(self))
        self.stacked_widget.addWidget(EncryptView(self))
        self.stacked_widget.addWidget(DecryptView(self))

    def switch_view(self, index: int):
        self.stacked_widget.setCurrentIndex(index)