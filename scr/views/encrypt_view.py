from views.base_window import BaseWindow
from services.cipher_service import CipherService

class EncryptView(BaseWindow):
    def __init__(self, controller):
        super().__init__("Data Encryption", controller)
        self.action_button.setText("Encrypt")
        self.action_button.clicked.connect(self.process)

    def process(self):
        try:
            result = CipherService.encrypt(self.input_field.text())
            self.result_label.setText(f"Result: {result}")
            self.result_label.setStyleSheet("color: green; font-weight: bold; font-size: 14px;")
        except ValueError as e:
            self.show_error(str(e))