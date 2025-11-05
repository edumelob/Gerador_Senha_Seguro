from generator import PasswordGenerator

def main():
    print("🔐 GERADOR DE SENHAS SEGURAS 🔐")

    try:
        length = int(input("Tamanho da senha: "))
        use_numbers = input("Incluir números? (s/n): ").lower() == "s"
        use_symbols = input("Incluir símbolos? (s/n): ").lower() == "s"

        generator = PasswordGenerator(length, use_numbers, use_symbols)
        password = generator.generate()

        print(f"\n✅ Senha gerada: {password}")
        PasswordGenerator.save_to_file(password)
        print("💾 Senha salva em 'passwords.txt'")

    except ValueError as e:
        print(f"Erro: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    main()
