# Quiz bot (aiogram 3)

Бот-викторина: 5 вопросов, подсчёт результата, кнопка «Сыграть снова».

## Структура
- `main.py` — запуск бота
- `config.py` — токен из `.env`
- `handlers.py` — вопросы, состояния FSM, все обработчики
- `keyboards.py` — inline-клавиатуры (варианты ответа, «Сыграть снова»)

## Запуск (Linux)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # впишите токен
python main.py
```
