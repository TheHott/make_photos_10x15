from configparser import ConfigParser

config_filename = 'config.ini'

parser = ConfigParser()

def is_change_resolution_to_10x15():
    param_value = get_param(section='options', var_name='change_resolution_to_10x15')
    return param_value == 'True' or param_value == 'true'

def get_default_photos_path():
    return get_param(section='path', var_name='photo_directory')

def get_param(filename=config_filename, section=None, var_name=None):
    parser.read(filename, "utf-8")

    if parser.has_section(section):
        param = parser.get(section, var_name)
    else:
        raise Exception(f'Ошибка! Секция {section} не найдена в файле {filename}')

    return param