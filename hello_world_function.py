import uuid

def print_hello():
    print('Привет, мир!')

# Генерация случайного имени файла
random_filename = f'hello_output_{str(uuid.uuid4())[:8]}.txt'

# Вызов функции и сохранение вывода в файл
with open(random_filename, 'w', encoding='utf-8') as f:
    from io import StringIO
    import sys
    old_stdout = sys.stdout
    sys.stdout = f
    print_hello()
    sys.stdout = old_stdout

print(f'Функция выполнена, вывод сохранён в {random_filename}')