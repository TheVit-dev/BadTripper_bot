from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo


def first_choice():     #choice Pilot or Double
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Пилот", callback_data="choice_pilot")],
            [InlineKeyboardButton(text="Двойка", callback_data="choice_double")]
        ]
    )


def get_menu():     # choice from menu after registration
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Запустить трекер", callback_data="run_tracker", web_app= WebAppInfo(url="https://interjectorily-childish-lakita.ngrok-free.dev/users/map"))],
            [InlineKeyboardButton(text="Настройки профиля", callback_data="profile_settings")],
            [InlineKeyboardButton(text="Инфо", callback_data="info_bot")]
        ] 
    )


def get_next():     #open menu first buuton
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Открыть меню", callback_data="open_menu")]
        ]
    )


def get_main_inline_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Создать профиль", callback_data="create_profile")],
            [InlineKeyboardButton(text="Назад", callback_data="cancel_to_choice")]
        ]
    )



def profile_settings_user():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Мой профиль", callback_data="profile_data")],
            [InlineKeyboardButton(text="Редактировать Профиль", callback_data="edit_profile_data")],
            [InlineKeyboardButton(text="Назад", callback_data="cancel_to_menu")]



        ]
    )