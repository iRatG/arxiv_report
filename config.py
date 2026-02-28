import os
from dotenv import load_dotenv

load_dotenv()

# Arxiv search settings
ARXIV_QUERIES = [
    "AI agents LLM",
    "multi-agent systems artificial intelligence",
    "autonomous agents reinforcement learning mathematics",
    "large language models reasoning",
    "agentic AI mathematical foundations",
]

MAX_RESULTS_PER_QUERY = 5
MAX_SUMMARY_CHARS = 4000

# Perplexity API
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY", "")
PERPLEXITY_BASE_URL = "https://api.perplexity.ai"
PERPLEXITY_MODEL = "sonar-pro"  # sonar-pro имеет доступ к интернету

# Categories to filter (arxiv categories)
ARXIV_CATEGORIES = [
    "cs.AI",
    "cs.LG",
    "cs.MA",  # Multi-agent systems
    "math.OC", # Optimization & Control
    "stat.ML",
]
