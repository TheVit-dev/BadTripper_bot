from bot_telegram.config import FASTAPI_URL
from bot_telegram.states.user_states import UserState, user_names_reg
from bot_telegram.keyboards.inline import get_next, get_menu, profile_settings_user
from aiogram import Router, F, types
from aiogram.types import CallbackQuery, Message, FSInputFile
from aiogram.fsm.context import FSMContext

import aiohttp


router = Router()


@router.callback_query(F.data == "create_profile") #1.1 StateWrite
async def process_create_profile(callback: types.CallbackQuery, state: FSMContext):
    # Удаляем сообщение с инлайн-кнопками ("Создать профиль / Назад")
    await callback.message.delete()
    
    # Отправляем запрос на ввод имени
    sent_msg = await callback.message.answer("Введите имя:")
    # Сохраняем ID этого сообщения, чтобы потом удалить
    await state.update_data(prompt_msg_id=sent_msg.message_id)
    await state.set_state(UserState.user_name_reg)
    await callback.answer()  # убираем "часики" на кнопке





@router.message(UserState.user_name_reg) #1.2 request to FastAPI and return result
async def save_name(message: Message, state: FSMContext):


    #
    user_name_save: str = message.text
    user_names_reg[message.from_user.id] = user_name_save
    telegram_id = message.from_user.id

    data_value = {
        "ident": telegram_id,
        "name": user_name_save,
        "model_bike": "#"
    }

    async with aiohttp.ClientSession() as session:
        async with session.post(
            f"{FASTAPI_URL}/users/ident_and_create_user",
            json=data_value
        ) as resp:
            if resp.status == 200:
                result = await resp.json()
                # Получаем ID сообщения с запросом
                data = await state.get_data()
                prompt_msg_id = data.get('prompt_msg_id')

                await message.delete()
                
                if prompt_msg_id:
                    try:
                        await message.bot.delete_message(chat_id=message.chat.id, message_id=prompt_msg_id)
                    except Exception as e:
                        print(f"Не удалось удалить сообщение: {e}")

                await message.answer(f"✅: {result['message']}", reply_markup= get_next())
            else:
                await message.answer("🚫: Ошибка при создании профиля!")

    print(user_names_reg)
    await state.clear() 

@router.callback_query(F.data == "open_menu")
async def process_create_profile_settings(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.answer() 
    photo = FSInputFile("data_img/menu_ex.jpg")
    await callback.message.answer_photo(photo=photo, reply_markup=get_menu())


@router.callback_query(F.data == "profile_settings")
async def get_setting(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.message.answer("Редактировать профиль:", reply_markup=profile_settings_user())




 