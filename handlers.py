from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from keyboards import answers_keyboard, play_again_keyboard

router = Router()

QUESTIONS = [
    {
        "text": "Какая функция в Python выводит данные на экран?",
        "options": ["input()", "print()", "echo()", "show()"],
        "correct": 1,
    },
    {
        "text": "Какой тип данных в Python неизменяемый?",
        "options": ["list", "dict", "tuple", "set"],
        "correct": 2,
    },
    {
        "text": "Что вернёт len([1, 2, 3, 4])?",
        "options": ["3", "4", "5", "Ошибку"],
        "correct": 1,
    },
    {
        "text": "Как называется библиотека для Telegram-ботов, которую мы используем?",
        "options": ["aiogram", "django", "flask", "pandas"],
        "correct": 0,
    },
    {
        "text": "Какой символ начинает комментарий в Python?",
        "options": ["//", "#", "--", "/*"],
        "correct": 1,
    },
]


# ---------- Состояния ----------
class Quiz(StatesGroup):
    in_progress = State()


# ---------- Вспомогательные функции ----------
async def send_question(message: Message, index: int) -> None:
    question = QUESTIONS[index]
    await message.answer(
        f"Вопрос {index + 1} из {len(QUESTIONS)}:\n{question['text']}",
        reply_markup=answers_keyboard(index, question["options"]),
    )


async def start_quiz(message: Message, state: FSMContext) -> None:
    await state.clear()  # сбрасываем всё, что осталось от прошлой игры
    await state.set_state(Quiz.in_progress)
    await state.update_data(index=0, score=0)
    await message.answer("Начинаем викторину! 🎯")
    await send_question(message, 0)


async def finish_quiz(message: Message, state: FSMContext, score: int) -> None:
    total = len(QUESTIONS)
    if score == total:
        comment = "Отлично! Всё верно! 🏆"
    elif score >= total / 2:
        comment = "Хороший результат! 👍"
    else:
        comment = "Попробуйте ещё раз — получится лучше! 💪"

    await message.answer(
        f"Викторина завершена!\nВаш результат: {score} из {total}\n{comment}",
        reply_markup=play_again_keyboard(),
    )
    await state.clear()  # очищаем состояние в конце викторины



@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        f"Привет, {message.from_user.first_name}! Это бот-викторина.\n"
        "Напишите /quiz, чтобы начать, или /help для списка команд."
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "Доступные команды:\n"
        "/start — приветствие\n"
        "/quiz — начать викторину\n"
        "/help — список команд"
    )


@router.message(Command("quiz"))
async def cmd_quiz(message: Message, state: FSMContext) -> None:
    await start_quiz(message, state)



@router.callback_query(Quiz.in_progress, F.data.startswith("ans:"))
async def process_answer(callback: CallbackQuery, state: FSMContext) -> None:
    _, q_index, option_index = callback.data.split(":")
    q_index, option_index = int(q_index), int(option_index)

    data = await state.get_data()
    current = data.get("index", 0)
    score = data.get("score", 0)


    if q_index != current:
        await callback.answer("Этот вопрос уже пройден.")
        return

    question = QUESTIONS[current]
    is_correct = option_index == question["correct"]
    if is_correct:
        score += 1
        verdict = "✅ Верно!"
    else:
        verdict = f"❌ Неверно. Правильный ответ: {question['options'][question['correct']]}"

    # Убираем кнопки и показываем результат ответа
    await callback.message.edit_text(
        f"Вопрос {current + 1} из {len(QUESTIONS)}:\n{question['text']}\n\n"
        f"Ваш ответ: {question['options'][option_index]}\n{verdict}"
    )
    await callback.answer()

    current += 1
    if current >= len(QUESTIONS):
        await finish_quiz(callback.message, state, score)
    else:
        await state.update_data(index=current, score=score)
        await send_question(callback.message, current)



@router.callback_query(F.data.startswith("ans:"))
async def answer_outside_quiz(callback: CallbackQuery) -> None:
    await callback.answer("Викторина не запущена. Напишите /quiz.", show_alert=True)



@router.callback_query(F.data == "play_again")
async def play_again(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.answer()
    await start_quiz(callback.message, state)
