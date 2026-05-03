import argparse
import random
import string
import sys

def generate_password(length, use_digits=True, use_special=True):
    # Базовый набор символов (буквы)
    characters = string.ascii_letters
    
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    if length < 4:
        print("Ошибка: Длина пароля должна быть не менее 4 символов.")
        sys.exit(1)

    # Генерация пароля
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    parser = argparse.ArgumentParser(description="CLI утилита для генерации надежных паролей.")
    
    parser.add_argument('-l', '--length', type=int, default=12, help="Длина пароля (по умолчанию: 12)")
    parser.add_argument('--no-digits', action='store_true', help="Исключить цифры из пароля")
    parser.add_argument('--no-special', action='store_true', help="Исключить спецсимволы из пароля")

    args = parser.parse_args()

    password = generate_password(
        length=args.length,
        use_digits=not args.no_digits,
        use_special=not args.no_special
    )

    print(f"🔒 Ваш сгенерированный пароль: {password}")

if __name__ == "__main__":
    main()
