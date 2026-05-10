class CipherService:
    @staticmethod
    def encrypt(data: str) -> str:
        if not data.isdigit() or len(data) != 6:
            raise ValueError("Los datos deben ser un número entero de exactamente 6 dígitos.")
        
        # Shift digits: (digit + 7) % 10
        shifted = [(int(digit) + 7) % 10 for digit in data]
        
        # Swap positions: 1st with 3rd, 2nd with 4th, 5th with 6th
        shifted[0], shifted[2] = shifted[2], shifted[0]
        shifted[1], shifted[3] = shifted[3], shifted[1]
        shifted[4], shifted[5] = shifted[5], shifted[4]
        
        return "".join(map(str, shifted))

    @staticmethod
    def decrypt(data: str) -> str:
        if not data.isdigit() or len(data) != 6:
            raise ValueError("Los datos deben ser un número entero de exactamente 6 dígitos.")
        
        digits = [int(digit) for digit in data]
        
        # Reverse swaps
        digits[0], digits[2] = digits[2], digits[0]
        digits[1], digits[3] = digits[3], digits[1]
        digits[4], digits[5] = digits[5], digits[4]
        
        # Reverse shift: (digit - 7) % 10
        # En Python, el módulo maneja números negativos correctamente de forma nativa
        original = [(digit - 7) % 10 for digit in digits]
        
        return "".join(map(str, original))