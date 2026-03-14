import logging 

logger = logging.getLogger(__name__)
from aiogram.filters import Command
from aiogram.types import BotCommand
import logging 

logger = logging.getLogger(__name__)


START_COMMAND = Command("start")   
ADD_COMMAND = Command("add")       
LIST_COMMAND = Command("list")     


START_BOT_COMMAND = BotCommand(
    command="start",
    description="Почати роботу з ботом"
)

ADD_BOT_COMMAND = BotCommand(
    command="add",
    description="Додати нове авто"
)

LIST_BOT_COMMAND = BotCommand(
    command="list",
    description="Показати всі авто"
)