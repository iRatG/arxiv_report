import arxiv
from datetime import datetime, timedelta
from config import ARXIV_QUERIES, MAX_RESULTS_PER_QUERY, ARXIV_CATEGORIES

DAYS_LOOKBACK = 45


def fetch_papers(
    queries=None,
    max_results=MAX_RESULTS_PER_QUERY,
    categories=None,
):
    """
    Fetches papers from arxiv by queries and optional category filters.
    Only returns papers from the last DAYS_LOOKBACK days.
    Returns deduplicated list of arxiv.Result objects.
    """
    queries = queries or ARXIV_QUERIES
    categories = categories or ARXIV_CATEGORIES

    cutoff = (datetime.now() - timedelta(days=DAYS_LOOKBACK)).replace(tzinfo=None)

    seen_ids = set()
    papers = []

    client = arxiv.Client()

    for query in queries:
        cat_filter = " OR ".join(f"cat:{c}" for c in categories)
        full_query = f"({query}) AND ({cat_filter})"

        # Fetch more than needed — date filter will reduce the count
        search = arxiv.Search(
            query=full_query,
            max_results=max_results * 10,
            sort_by=arxiv.SortCriterion.SubmittedDate,
            sort_order=arxiv.SortOrder.Descending,
        )

        try:
            count = 0
            for paper in client.results(search):
                if count >= max_results:
                    break
                published = paper.published.replace(tzinfo=None)
                if published < cutoff:
                    break  # sorted by date desc, so older ones follow
                paper_id = paper.entry_id
                if paper_id not in seen_ids:
                    seen_ids.add(paper_id)
                    papers.append(paper)
                    count += 1
        except Exception as e:
            print(f"[fetcher] Error fetching query '{query}': {e}")

    return papers


def paper_to_dict(paper):
    """Converts arxiv.Result to a plain dict for further processing."""
    return {
        "id": paper.entry_id,
        "title": paper.title,
        "authors": [a.name for a in paper.authors],
        "abstract": paper.summary,
        "published": paper.published.strftime("%Y-%m-%d"),
        "categories": paper.categories,
        "pdf_url": paper.pdf_url,
        "arxiv_url": f"https://arxiv.org/abs/{paper.get_short_id()}",
    }
