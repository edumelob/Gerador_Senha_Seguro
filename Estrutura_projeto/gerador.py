import random
import string

class PasswordGenerator:
    def __init__(self, length=8, use_numbers=True, use_symbols=True):
        self.length = length
        self.use_numbers = use_numbers
        self.use_symbols = use_symbols

    def generate(self):
        """Gera uma senha com base nas configurações do usuário."""
        characters = string.ascii_letters  # Letras maiúsculas e minúsculas

        if self.use_numbers:
            characters += string.digits
        if self.use_symbols:
            characters += string.punctuation

        if self.length < 4:
            raise ValueError("A senha deve ter pelo menos 4 caracteres.")

        password = ''.join(random.choice(characters) for _ in range(self.length))
        return password

    @staticmethod
    def save_to_file(password, filename="passwords.txt"):
        """Salva a senha gerada em um arquivo."""
        with open(filename, "a") as file:
            file.write(password + "\n")
