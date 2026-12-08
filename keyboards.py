from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def answers_keyboard(question_index: int, options: list[str]) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=option, callback_data=f"ans:{question_index}:{i}")]
            for i, option in enumerate(options)
        ]
    )


def play_again_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔄 Сыграть снова", callback_data="play_again")]
        ]
    )
