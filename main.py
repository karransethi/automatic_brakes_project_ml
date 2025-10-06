import sys
from main_component.exception import RaiseException
from main_component.logger import logging

if __name__ == "__main__":
    try:
        logging.info("Start debuginnggggggg")
        4/0
    except Exception as e:
        raise RaiseException(e, sys)