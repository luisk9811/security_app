from views.base_window import BaseWindow
from services.cipher_service import CipherService

class EncryptView(BaseWindow):
    def __init__(self, controller):
        super().__init__("Cifrado de Datos", controller)
        self.action_button.setText("Cifrar")
        self.action_button.clicked.connect(self.process)

    def process(self):
        try:
            result = CipherService.encrypt(self.input_field.text())
            self.result_label.setText(f"Resultado: {result}")
            self.result_label.setStyleSheet("color: green; font-weight: bold; font-size: 14px;")
        except ValueError as e:
            self.show_error(str(e))