import os
import configparser


class ConfigReader:

    config = configparser.ConfigParser()

    config_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "config",
        "config.ini"
    )

    config.read(config_path)

    @classmethod
    def get(cls, key):

        return cls.config["DEFAULT"][key]