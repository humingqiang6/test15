import random
import string

def generate_random_filename(length=10, prefix='script_', suffix='.py'):
    letters = string.ascii_lowercase + string.digits
    random_part = ''.join(random.choice(letters) for _ in range(length))
    return f'{prefix}{random_part}{suffix}'

def print_hello():
    print('Привет, мир!')

if __name__ == '__main__':
    random_filename = generate_random_filename()
    with open(random_filename, 'w', encoding='utf-8') as f:
        f.write('def print_hello():\n    print("Привет, мир!")\n\nif __name__ == "__main__":\n    print_hello()\n')

    print(f'Функция сохранена в файл: {random_filename}')