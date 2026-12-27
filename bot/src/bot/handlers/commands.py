from aiogram import F, Router 
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

router = Router(name="help") 


@router.message(Command("help", "ajuda"))
async def on_help_message(message: Message, command: CommandObject):
    if not command.args:
        await message.answer("Aqui esta")
    else:
        await message.answer("Nao posso te ajudar com isso")
    

