import logging
import os


class LogGen:

    @staticmethod
    def loggen():

        os.makedirs(
            "reports/logs",
            exist_ok=True
        )

        logger = logging.getLogger()

        logger.setLevel(logging.INFO)

        # REMOVE DUPLICATE HANDLERS
        if logger.hasHandlers():
            logger.handlers.clear()

        # FILE HANDLER
        file_handler = logging.FileHandler(
            "reports/logs/execution.log",
            mode="w"
        )

        formatter = logging.Formatter(
            "%(asctime)s : %(levelname)s : %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

        # CONSOLE HANDLER
        console_handler = logging.StreamHandler()

        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)

        return logger