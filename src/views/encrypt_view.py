from views.base_window import BaseWindow
from services.cipher_service import CipherService

class EncryptView(BaseWindow):

    def __init__(self, controller):
        # Inicializa la ventana de cifrado
        super().__init__("Cifrado de Datos", controller)

        # Configura el botón para ejecutar el cifrado
        self.action_button.setText("Cifrar")
        self.action_button.clicked.connect(self.process)

    def process(self):
        try:
            # Cifra el valor ingresado y muestra el resultado
            result = CipherService.encrypt(self.input_field.text())
            self.result_label.setText(f"Resultado: {result}")
            self.result_label.setStyleSheet(
                "color: green; font-weight: bold; font-size: 14px;"
            )

        except ValueError as e:
            # Muestra un error si la entrada no es válida
            self.show_error(str(e))