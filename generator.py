# Генераторы уникальных тестовых данных для регистрации
import random
import string

import data


# Генерирует email в формате: имя_фамилия_номер_когорты_3_цифры@домен
# Пример: fedor_zaharov_58_123@yandex.ru
def generate_email():
    return f"fedor_zaharov_58_{random.randint(100, 999)}@yandex.ru"


# Генерирует пароль из 8 символов (буквы + цифры), проходит минимальную проверку
def generate_password():
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(8))