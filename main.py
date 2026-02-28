"""
arxiv_report — модуль получения и обзора статей с arxiv.org
Результат: готовые блоки для Telegram-канала на русском языке
"""

import sys
import io
import argparse

from fetcher import fetch_papers, paper_to_dict
from extractor import get_github_link
from summarizer import generate_summary, validate_api_key
from formatter import format_post, print_post
from seen import load_seen, save_seen

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


def process_papers(queries=None, max_results=3):
    validate_api_key()

    papers_raw = fetch_papers(queries=queries, max_results=max_results)
    seen_ids = load_seen()

    new_papers = [p for p in papers_raw if p.entry_id not in seen_ids]
    skipped = len(papers_raw) - len(new_papers)

    print(f"[main] Найдено: {len(papers_raw)}, новых: {len(new_papers)}, пропущено (уже видели): {skipped}")

    posts = []
    processed_ids = set()

    for i, raw in enumerate(new_papers, 1):
        paper = paper_to_dict(raw)
        print(f"\n[{i}/{len(new_papers)}] Обрабатываю: {paper['title'][:60]}...")

        github_link = get_github_link(paper)
        print(f"  GitHub: {github_link or 'не найден'}")

        print(f"  Генерирую обзор...")
        try:
            summary = generate_summary(paper)
        except Exception as e:
            print(f"  [!] Ошибка генерации обзора: {e}. Пропускаю статью.")
            continue

        post = format_post(paper, summary, github_link)
        posts.append(post)
        print_post(post)

        processed_ids.add(raw.entry_id)

    # Save all seen IDs at once after the loop
    if processed_ids:
        seen_ids.update(processed_ids)
        save_seen(seen_ids)
        print(f"\n[main] Сохранено {len(processed_ids)} новых ID в seen_papers.json")

    return posts


def main():
    parser = argparse.ArgumentParser(description="arxiv paper digest for Telegram")
    parser.add_argument(
        "--query", nargs="+", help="Custom search queries", default=None
    )
    parser.add_argument(
        "--max", type=int, default=3, help="Max papers per query (default: 3)"
    )
    args = parser.parse_args()

    process_papers(queries=args.query, max_results=args.max)


if __name__ == "__main__":
    main()
