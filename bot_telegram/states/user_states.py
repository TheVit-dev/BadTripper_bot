from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup


class UserState(StatesGroup):

    user_name_reg = State()        
    user_name_edit = State()
   


storage = MemoryStorage()

user_names_reg = {}

user_names_edit_prf = {}