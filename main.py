from pathlib import Path

import img_tools
import config
import os

photo_path = input(f"Фотографии для редактирования находятся по пути: {config.get_default_photos_path()}\n\nНажмите Enter, если да, либо введите другой путь\n(путь по умолчанию можно изменить в config.ini)\n")

if photo_path != "" and os.path.exists(photo_path):
    print(f"\nНайдена папка: {photo_path}")
    source_dir = Path(photo_path)
else:
    source_dir = Path(config.get_default_photos_path())

img_tools.create_print_images(source_dir)