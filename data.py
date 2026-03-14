import logging
import json
from pydantic import BaseModel

logger = logging.getLogger(__name__)

class Car(BaseModel):
    brand: str
    model: str
    type: str
    price: int

def get_cars(file_path: str = "cars.json", car_id: int | None = None) -> list[dict] | dict:
    """
    Повертає всі авто або конкретне авто по індексу.
    """
    try:
        with open(file_path, 'r', encoding="utf-8") as fp:
            cars = json.load(fp)
            if car_id is not None and 0 <= car_id < len(cars):
                logger.info(f"Вивід авто з id={car_id}")
                return cars[car_id]
            logger.info("Вивід усіх авто")
            return cars
    except FileNotFoundError:
        logger.error(f"Файл {file_path} не знайдено")
        return []
    except json.JSONDecodeError as e:
        logger.error(f"Помилка читання JSON: {e}")
        return []