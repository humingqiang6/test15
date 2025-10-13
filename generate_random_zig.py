import random
import string
import os
import shutil

# Определите путь к исходному файлу
source_file = '/workspace/point_struct.zig'

# Сгенерируйте случайное имя файла
random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
random_file = f'/workspace/{random_name}.zig'

# Копируем содержимое из исходного файла в файл со случайным именем
shutil.copyfile(source_file, random_file)

print(f"Zig файл создан со случайным именем: {random_file}")