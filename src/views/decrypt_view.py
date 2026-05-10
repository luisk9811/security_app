from views.base_window import BaseWindow
from services.cipher_service import CipherService

class DecryptView(BaseWindow):

    def __init__(self, controller):
        # Inicializa la ventana de descifrado
        super().__init__("Descifrado de Datos", controller)

        # Configura el botón para ejecutar el descifrado
        self.action_button.setText("Descifrar")
        self.action_button.clicked.connect(self.process)

    def process(self):
        try:
            # Descifra el valor ingresado y muestra el resultado
            result = CipherService.decrypt(self.input_field.text())
            self.result_label.setText(f"Resultado: {result}")
            self.result_label.setStyleSheet(
                "color: blue; font-weight: bold; font-size: 14px;"
            )

        except ValueError as e:
            # Muestra un error si la entrada no es válida
            self.show_error(str(e))