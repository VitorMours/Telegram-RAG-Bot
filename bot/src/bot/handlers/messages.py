import httpx
import os
import logging 
import aiogram
from aiogram import F, Router 
from aiogram.types import Message 
from aiogram.filters import CommandStart 

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    # TODO: Adicionar mensagem de ajuda e introdução
    await message.answer("Ola, sou o Etuder bot, um bot focado em concurso publico, de maneira a facilitar as pessoas de viverem suas vidas")



