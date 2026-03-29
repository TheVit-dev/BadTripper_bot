from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile
from bot_telegram.keyboards.inline import first_choice, get_menu 

router = Router()

@router.callback_query(F.data == "cancel_to_choice")
async def handle_back(callback):
    await callback.answer()
    await callback.message.edit_text(
        "Приветсвуем в мототрекере BadTripper! Вы Пилот или Второй номер?",
        reply_markup = first_choice()
    )



@router.callback_query(F.data == "cancel_to_menu")
async def handle_back(callback):
    await callback.answer()
    await callback.message.delete()
    photo = FSInputFile("data_img/menu_ex.jpg")
    await callback.message.answer_photo(photo=photo, reply_markup=get_menu())

