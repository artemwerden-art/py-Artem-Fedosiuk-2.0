import logging 

logger = logging.getLogger(__name__)
from pydantic import BaseModel

class Car(BaseModel):
    brand: str
    model: str
    type: str
    price: int


cars = [
    Car(brand="Toyota", model="Camry", type="Седан", price=30000),
    Car(brand="Honda", model="Accord", type="Седан", price=28000),
    Car(brand="Audi", model="A6", type="Седан", price=45000),

    Car(brand="Toyota", model="Land Cruiser", type="Позашляховик", price=85000),
    Car(brand="BMW", model="X5", type="Позашляховик", price=70000),
    Car(brand="Mercedes", model="GLE", type="Позашляховик", price=75000),

    Car(brand="BMW", model="M4", type="Купе", price=78000),
    Car(brand="Audi", model="TT", type="Купе", price=50000),
    Car(brand="Toyota", model="Supra", type="Купе", price=52000),

    Car(brand="Ford", model="F150", type="Пікап", price=55000),
    Car(brand="Toyota", model="Hilux", type="Пікап", price=42000),
    Car(brand="Dodge", model="RAM 1500", type="Пікап", price=60000),

    Car(brand="Volvo", model="FH16", type="Вантажівка", price=120000),
    Car(brand="Scania", model="R500", type="Вантажівка", price=115000),
    Car(brand="MAN", model="TGX", type="Вантажівка", price=110000),
]

auto_types = list(set(car.type for car in cars))


def brands_by_type(type_name: str):
    return list(set(car.brand for car in cars if car.type == type_name))


def models_by_type_and_brand(type_name: str, brand_name: str):
    return [car.model for car in cars if car.type == type_name and car.brand == brand_name]


def price_by_model(type_name: str, brand_name: str, model_name: str):
    for car in cars:
        if car.type == type_name and car.brand == brand_name and car.model == model_name:
            return car.price
    return None

def show_data(data: list[dict]) -> None:
    for person in data:
        print(f"{person.get('id')} -> {person.get('name')}")



