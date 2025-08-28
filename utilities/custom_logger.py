import logging
from colorama import Fore, Style, init

init(autoreset=True) #Automatically reset color after each log

class LogGen():
    @staticmethod
    def loggen():
        logging.basicConfig(filename='/Users/syansingh/PycharmProjects/saucedemo/logs/automation.log',level=logging.INFO, force=True,filemode='w',
                            format='%(asctime)s: %(levelname)s: %(message)s',
                            datefmt='%d|%m|%Y  %I:%M:/%S %p')
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)
        return logger