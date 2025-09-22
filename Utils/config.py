import configparser
import os
import  sys


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.ini")


config = configparser.ConfigParser()
config.read(CONFIG_PATH)

def get_config(section, key):
    try:
        return config[section][key]
    except KeyError:
        print(f"❌ Missing [{section}] or key '{key}' in config.ini")
        sys.exit(1)

Base_url = get_config("app","url")
username = get_config("app","username")
password = get_config("app","password")

db = {
    "host":get_config("db","host"),
    "user":get_config("db","user"),
    "password":get_config("db","password"),
    "database":get_config("db","database")
}


