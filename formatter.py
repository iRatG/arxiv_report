import re


def escape_md(text):
    """Escapes Telegram MarkdownV2 special characters in plain text."""
    special = r"\_*[]()~`>#+-=|{}.!"
    return re.sub(r"([" + re.escape(special) + r"])", r"\\\1", text)


def format_post(paper, summary, github_link):
    authors_str = ", ".join(paper["authors"][:3])
    if len(paper["authors"]) > 3:
        authors_str += f" и др. ({len(paper['authors'])} авт.)"

    lines = [
        f"📄 *{escape_md(paper['title'])}*",
        f"",
        f"👥 {escape_md(authors_str)}",
        f"📅 {paper['published']}",
        f"",
        summary,
        f"",
        f"🔗 [Читать на arxiv]({paper['arxiv_url']})",
    ]

    if github_link:
        lines.append(f"💻 [GitHub репозиторий]({github_link})")
    else:
        lines.append(f"💻 GitHub: не найден")

    return "\n".join(lines)


def print_post(post):
    separator = "=" * 60
    print(f"\n{separator}\n")
    print(post)
    print(f"\n{separator}\n")
