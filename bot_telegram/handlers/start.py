from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from bot_telegram.keyboards.inline import get_main_inline_keyboard, first_choice



router = Router()



@router.message(CommandStart())
async def cmd_start(message: Message):


    await message.answer(
        "Приветсвуем в мототрекере BadTripper! Вы Пилот или Второй номер?",
        reply_markup = first_choice()
    )

@router.callback_query(F.data == "choice_pilot")
async def choice_button_pilot(callback):

    await callback.message.edit_text("Вам необходимо создать профиль, указать ваше имя, модель мотоцикла и возвраст. Выберите действие:",
                                      reply_markup=get_main_inline_keyboard())
    




@router.callback_query(F.data == "choice_double")
async def choice_button_double(callback):

    await callback.message.edit_text("Вам необходимо создать профиль, указать ваше имя, модель мотоцикла и возвраст. Выберите действие:",
                                      reply_markup=get_main_inline_keyboard())
