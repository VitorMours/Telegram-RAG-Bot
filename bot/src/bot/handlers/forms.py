from aiogram.fsm.state import StatesGroup, State

class RegisterForm(StatesGroup):
    first_name = State()
    last_name = State()
    email = State()
    password = State()
