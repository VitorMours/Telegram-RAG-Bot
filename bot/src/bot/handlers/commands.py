from aiogram import F, Router 
from aiogram.filters import Command, CommandObject
from aiogram.types import Message, ReplyKeyboardRemove
from .forms import RegisterForm
from aiogram.fsm.context import FSMContext

router = Router(name="help") 


@router.message(Command("help", "ajuda"))
async def on_help_message(message: Message, command: CommandObject):
    if not command.args:
        await message.answer("Aqui esta")
    else:
        await message.answer("Nao posso te ajudar com isso")
    

@router.message(Command("register"))
async def register(message: Message, state: FSMContext) -> None:
    await state.set_state(RegisterForm.first_name)
    await message.answer("Olá! Qual o seu nome?", reply_markup=ReplyKeyboardRemove())


@router.message(RegisterForm.first_name)
async def register_first_name(message: Message, state: FSMContext):
    await message.answer("Criando conta")
    



