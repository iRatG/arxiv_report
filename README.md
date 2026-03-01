# arxiv_report

Модуль для автоматического дайджеста научных статей с [arxiv.org](https://arxiv.org).

Парсит свежие статьи по темам ИИ, агентных систем и математических методов, генерирует читаемый обзор на русском языке через Perplexity API и форматирует результат для публикации в Telegram-канале.

## Что делает

- Ищет статьи по заданным запросам в категориях `cs.AI`, `cs.LG`, `cs.MA`, `math.OC`, `stat.ML`
- Фильтрует статьи — только за последние 45 дней
- Не показывает одно и то же дважды (дедупликация по ID)
- Генерирует обзор на русском языке до 4000 символов
- Определяет наличие GitHub-репозитория в статье
- Форматирует готовый пост для Telegram (MarkdownV2)

## Установка

```bash
git clone https://github.com/iRatG/arxiv_report.git
cd arxiv_report

python -m venv venv
venv/Scripts/activate        # Windows
# source venv/bin/activate   # Linux/Mac

pip install -r requirements.txt
```

## Настройка

Создай файл `.env` в корне проекта:

```
PERPLEXITY_API_KEY=твой_ключ_perplexity
```

Ключ получить: [perplexity.ai](https://www.perplexity.ai/settings/api)

## Запуск

```bash
# 3 статьи по каждому запросу из config.py
python main.py

# Задать количество статей на запрос
python main.py --max 2

# Свой поисковый запрос
python main.py --query "multi-agent reinforcement learning"

# Несколько запросов
python main.py --query "LLM agents" "AI planning" --max 2
```

## Структура проекта

```
arxiv_report/
├── config.py        — запросы, категории, параметры API
├── fetcher.py       — получение статей с arxiv
├── extractor.py     — поиск GitHub-ссылок в тексте
├── summarizer.py    — генерация обзора через Perplexity API
├── formatter.py     — форматирование поста для Telegram
├── seen.py          — дедупликация (seen_papers.json)
├── main.py          — точка входа
└── requirements.txt
```

## Пример вывода

```
📄 *Model Agreement via Anchoring*

👥 Eric Eaton, Surbhi Goel, Marcel Hussing и др. (7 авт.)
📅 2026-02-26

📌 Хотите, чтобы ваши ML-модели наконец-то договорились между собой?
🔍 Что исследовали и зачем...
⚙️ Как работает метод...
📊 Ключевые результаты...
💡 Почему важно...

🔗 [Читать на arxiv](https://arxiv.org/abs/...)
💻 GitHub: не найден
```

## Зависимости

- `arxiv` — клиент для arxiv.org API
- `requests` — HTTP-запросы к Perplexity API
- `python-dotenv` — загрузка `.env` файла

## Интеграция

Модуль спроектирован как отдельный компонент. Функция `process_papers()` из `main.py` возвращает список готовых постов — можно подключить к любому механизму публикации в Telegram.

```python
from main import process_papers

posts = process_papers(queries=["AI agents"], max_results=5)
for post in posts:
    # отправить в Telegram
    bot.send_message(chat_id, post, parse_mode="MarkdownV2")
```
