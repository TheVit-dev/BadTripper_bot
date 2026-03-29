from bot_telegram.states.user_states import UserState, user_names_edit_prf
from bot_telegram.config import FASTAPI_URL
from bot_telegram.keyboards.inline import get_next
from aiogram import Router, F, types
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
import aiohttp

router = Router()


@router.callback_query(F.data == "profile_data") #1 check active profile name in database
async def process_create_profile_settings(callback: types.CallbackQuery):
    telegram_id = callback.from_user.id


    async with aiohttp.ClientSession() as session:
        async with session.get(f"{FASTAPI_URL}/users/check_my_name/{telegram_id}") as resp:
            if resp.status == 200:
                result = await resp.json()
                await callback.answer(f"Ваше текущее имя: {result['message']}", show_alert=True)

            



@router.callback_query(F.data == "edit_profile_data")       #2.1 edit_profile StateInput
async def process_create_profile_settings(callback: types.CallbackQuery, state: FSMContext):
    # Удаляем сообщение с инлайн-кнопками ("Создать профиль / Назад")
    await callback.message.delete()
    # Отправляем запрос на ввод имени
    sent_msg = await callback.message.answer("Введите новое имя:")
    # Сохраняем ID этого сообщения, чтобы потом удалить
    await state.update_data(prompt_msg_id=sent_msg.message_id)
    await state.set_state(UserState.user_name_edit)
    await callback.answer() 


@router.message(UserState.user_name_edit)       #2.2 request to server and return result
async def edit_name(message: Message, state: FSMContext):


    #
    user_name_save1: str = message.text
    user_names_edit_prf[message.from_user.id] = user_name_save1
    telegram_id = message.from_user.id

    data_value = {
        "ident": telegram_id,
        "name": user_name_save1,
        "model_bike": "#"
    }

    async with aiohttp.ClientSession() as session:
        async with session.put(
            f"{FASTAPI_URL}/users/edit_name_user",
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

                await message.answer(f"✅Ваше имя изменено на: {result['message']}", reply_markup= get_next())
            else:
                await message.answer("🚫: Ошибка при создании профиля!")

    print(user_names_edit_prf)
    await state.clear() 