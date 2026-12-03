from pathlib import Path
from PIL import Image, ImageFilter, ImageOps

import config

def create_print_images(source_dir: Path):
    try:
        images_paths = get_images_paths(source_dir)

        if len(images_paths) == 0:
            print("В папке нет фотографий, ничего не делаю")
            return
        
        save_dir = str(source_dir) + "\\Для печати\\"
        Path(save_dir).mkdir(parents=True, exist_ok=True)

        for image_path in images_paths:
            create_print_image(image_path, save_dir)

        print(f"Папка с исходными фотографиями - {source_dir}")
        print(f"Отредактированные фото были сохранены в папку {save_dir}")
    except Exception as e:
        print(f"Произошла ошибка при печати. {e}")
    finally:
        input("----------------------------------------------\n" \
        "Нажмите Enter, чтобы закрыть программу")
    


def create_print_image(image_path, save_dir: Path):
    print(f"Редактирую фото - {image_path.name}")

    new_image_path = save_dir + image_path.name

    if new_image_path.endswith('.jpg') is False:
        new_image_path += ".jpg"

    img = open_image(image_path)
    
    blurred_background = create_blur_background(img)

    if blurred_background is not None:
        paste_img_on_blurred_background(img=img, background=blurred_background)
        img_to_save = blurred_background
    else:
        img_to_save = img

    if config.is_change_resolution_to_10x15() is True:
        target_size = get_target_size(img_to_save)
        img_to_save.thumbnail(target_size, Image.ANTIALIAS) # using thumbnail so img keeps the aspect ratio & doesn't go beyond it's original size

    img_to_save.save(new_image_path, format="JPEG")

    print(f"Фото сохранено по пути {new_image_path}\n")

def paste_img_on_blurred_background(img, background):
    img_w, img_h = img.size
    bg_w, bg_h = background.size
    
    offset = ((bg_w - img_w) // 2, (bg_h - img_h) // 2) # offset places original img directly in the center of a blurred one
    background.paste(img, offset)

def create_blur_background(img: Image):
    size_10_by_15 = get_10_by_15_size(img)
    if size_10_by_15 == img.size:
        print(f"Не пришлось редактировать - фото и так 10x15")
        return None
    
    blur = img.filter(ImageFilter.GaussianBlur(67))
    blur = blur.resize(size_10_by_15)
    return blur

def get_10_by_15_size(img: Image):
    og_width, og_height = img.size
    new_width, new_height = img.size

    if og_width <= og_height:
        new_width = (og_height / 15 * 10)
        if new_width < og_width: # we want to expand image, not make it shorter. change height instead of width
            new_width = og_width
            new_height = (og_width / 10 * 15)
    else:
        new_height = (og_width / 15 * 10)
        if new_height < og_height: # we want to expand image, not make it shorter. change width instead of height
            new_height = og_height
            new_width = (og_height / 10 * 15)

    return int(new_width), int(new_height)

def open_image(image_path):
    img = Image.open(image_path)
    return ImageOps.exif_transpose(img)

def get_images_paths(source_dir: Path):
    allowed_extensions = Image.registered_extensions()
    files = []

    for extension in allowed_extensions:
        files.extend(source_dir.glob('*' + extension))

    return files

def get_target_size(img):
    img_w, img_h = img.size

    if img_w > img_h:
        return (1818, 1228)
    else:
        return (1228, 1818)