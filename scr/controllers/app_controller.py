from PyQt6.QtWidgets import QMainWindow, QStackedWidget
from views.main_view import MainView
from views.encrypt_view import EncryptView
from views.decrypt_view import DecryptView

class AppController(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Secure Data Transmission")
        self.setFixedSize(450, 350)
        
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        self.stacked_widget.addWidget(MainView(self))     # Index 0
        self.stacked_widget.addWidget(EncryptView(self))  # Index 1
        self.stacked_widget.addWidget(DecryptView(self))  # Index 2

    def switch_view(self, index: int):
        self.stacked_widget.setCurrentIndex(index)