import re
import requests
from config import PERPLEXITY_API_KEY, PERPLEXITY_BASE_URL, PERPLEXITY_MODEL, MAX_SUMMARY_CHARS

SYSTEM_PROMPT = """Ты — научный редактор Telegram-канала об искусственном интеллекте.
Специализируешься на агентных системах, LLM и математических методах в ИИ.
Пишешь на русском языке — живо, понятно, увлекательно.
Избегай сухого академического стиля. Читатель должен захотеть открыть статью."""

SUMMARY_PROMPT = """Напиши обзор научной статьи для Telegram-канала.

Название: {title}
Авторы: {authors}
Опубликовано: {published}
Аннотация:
{abstract}

Требования:
- Строго до {max_chars} символов
- Язык: только русский
- Структура:
  📌 Яркая вводная фраза — о чём статья
  🔍 Что исследовали и зачем
  ⚙️ Как работает (метод, подход)
  📊 Ключевые результаты и цифры
  💡 Почему это важно / где применимо
- Не копируй аннотацию дословно
- Если есть математика — упомяни кратко и понятно"""


def validate_api_key():
    if not PERPLEXITY_API_KEY:
        raise ValueError("PERPLEXITY_API_KEY не задан. Проверь файл .env")


def generate_summary(paper):
    prompt = SUMMARY_PROMPT.format(
        title=paper["title"],
        authors=", ".join(paper["authors"][:5]),
        published=paper["published"],
        abstract=paper["abstract"],
        max_chars=MAX_SUMMARY_CHARS,
    )

    headers = {
        "Authorization": "Bearer " + PERPLEXITY_API_KEY,
        "Content-Type": "application/json",
    }

    payload = {
        "model": PERPLEXITY_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": 2000,
        "temperature": 0.7,
    }

    response = requests.post(
        PERPLEXITY_BASE_URL + "/chat/completions",
        json=payload,
        headers=headers,
        timeout=60,
    )
    response.raise_for_status()

    summary = response.json()["choices"][0]["message"]["content"].strip()

    # Remove Perplexity citation markers like [1], [2][3], etc.
    summary = re.sub(r"\[\d+\]", "", summary).strip()

    if len(summary) > MAX_SUMMARY_CHARS:
        summary = summary[:MAX_SUMMARY_CHARS - 3] + "..."

    return summary
