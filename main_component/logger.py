import logging
import os

file_name = "logs.log"
file_path = os.path.join(os.getcwd(), "logs")

os.makedirs(file_path, exist_ok=True)

full_path = os.path.join(file_path ,file_name)


logging.basicConfig(
    filename=full_path,
    format= "[ %(asctime)s ] %(lineno)d %(name)s - %(message)s - %(levelname)s ",
    level=logging.INFO,
)
