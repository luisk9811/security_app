class CipherService:
    @staticmethod
    def encrypt(data: str) -> str:
        # Valida que la entrada sea numérica y tenga exactamente 6 dígitos
        if not data.isdigit() or len(data) != 6:
            raise ValueError("Los datos deben ser un número entero de exactamente 6 dígitos.")

        # Desplaza cada dígito sumando 7 y aplicando módulo 10
        shifted = [(int(digit) + 7) % 10 for digit in data]

        # Intercambia posiciones específicas para alterar el orden original
        shifted[0], shifted[2] = shifted[2], shifted[0]
        shifted[1], shifted[3] = shifted[3], shifted[1]
        shifted[4], shifted[5] = shifted[5], shifted[4]

        # Convierte la lista de dígitos nuevamente en una cadena
        return "".join(map(str, shifted))

    @staticmethod
    def decrypt(data: str) -> str:
        # Valida que la entrada sea numérica y tenga exactamente 6 dígitos
        if not data.isdigit() or len(data) != 6:
            raise ValueError("Los datos deben ser un número entero de exactamente 6 dígitos.")

        # Convierte cada carácter en un entero
        digits = [int(digit) for digit in data]

        # Revierte los intercambios realizados durante el cifrado
        digits[0], digits[2] = digits[2], digits[0]
        digits[1], digits[3] = digits[3], digits[1]
        digits[4], digits[5] = digits[5], digits[4]

        # Revierte el desplazamiento aplicado durante el cifrado
        original = [(digit - 7) % 10 for digit in digits]

        # Convierte la lista de dígitos nuevamente en una cadena
        return "".join(map(str, original))