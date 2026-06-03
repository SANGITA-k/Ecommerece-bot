"""
utils.py
--------
Helper utilities for the ShopEase FAQ chatbot:
  - Input cleaning / normalisation
  - Keyword-based FAQ matching
  - Confidence scoring
  - Display / formatting helpers
"""

import re
import unicodedata
from difflib import SequenceMatcher
from responses import FAQ_DATABASE


# ──────────────────────────────────────────────
#  CONSTANTS
# ──────────────────────────────────────────────
GREETINGS   = {"hi", "hello", "hey", "hiya", "howdy", "greetings", "good morning",
               "good afternoon", "good evening", "what's up", "sup"}
GOODBYES    = {"bye", "goodbye", "exit", "quit", "quit()", "q", "see you", "later",
               "take care", "cya", "farewell", "tata"}
MENU_WORDS  = {"menu", "help", "topics", "list", "options", "what can you do",
               "show topics", "show menu", "all topics"}

SIMILARITY_THRESHOLD = 0.45   # fuzzy-match cut-off (0-1)
HIGH_CONFIDENCE      = 0.75   # show single answer directly
BOT_NAME             = "ShopEase Bot"
SEPARATOR            = "─" * 60


# ──────────────────────────────────────────────
#  INPUT CLEANING
# ──────────────────────────────────────────────
def clean_input(raw: str) -> str:
    """
    Normalise user input:
      • Strip leading/trailing whitespace
      • Lowercase
      • Remove accents / diacritics
      • Collapse multiple spaces
      • Remove punctuation except apostrophes (for contractions)
    """
    text = raw.strip().lower()
    # Normalise unicode (e.g. é → e)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    # Remove punctuation except apostrophes
    text = re.sub(r"[^\w\s']", " ", text)
    # Collapse whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenise(text: str) -> set:
    """Return a set of word tokens from cleaned text."""
    return set(text.split())


# ──────────────────────────────────────────────
#  INTENT DETECTION
# ──────────────────────────────────────────────
def detect_special_intent(cleaned: str) -> str | None:
    """
    Check for greeting / goodbye / menu intent.
    Returns one of: 'greeting', 'goodbye', 'menu', or None.
    """
    tokens = tokenise(cleaned)
    if tokens & GOODBYES or cleaned in GOODBYES:
        return "goodbye"
    if tokens & GREETINGS or cleaned in GREETINGS:
        return "greeting"
    if tokens & MENU_WORDS or cleaned in MENU_WORDS:
        return "menu"
    return None


# ──────────────────────────────────────────────
#  FAQ MATCHING
# ──────────────────────────────────────────────
def _keyword_score(cleaned_input: str, keywords: list[str]) -> float:
    """
    Score how well the user input matches a keyword list.
    Uses both exact token overlap and fuzzy subsequence matching.
    Returns a float in [0, 1].
    """
    tokens = tokenise(cleaned_input)
    best = 0.0

    for kw in keywords:
        kw_clean   = clean_input(kw)
        kw_tokens  = tokenise(kw_clean)

        # 1. Exact substring match (strong signal)
        if kw_clean in cleaned_input:
            best = max(best, 1.0)
            continue

        # 2. Token overlap (Jaccard-like)
        overlap = tokens & kw_tokens
        if overlap:
            union  = tokens | kw_tokens
            score  = len(overlap) / len(union)
            best   = max(best, score)

        # 3. Fuzzy string similarity
        sim = SequenceMatcher(None, cleaned_input, kw_clean).ratio()
        best = max(best, sim * 0.9)   # slight penalty vs exact

    return best


def find_best_matches(cleaned_input: str, top_n: int = 3) -> list[dict]:
    """
    Return the top-N FAQ matches sorted by descending confidence score.
    Each result dict: { 'faq': <faq_entry>, 'score': float }
    """
    scored = []
    for faq in FAQ_DATABASE:
        score = _keyword_score(cleaned_input, faq["keywords"])
        if score >= SIMILARITY_THRESHOLD:
            scored.append({"faq": faq, "score": score})

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_n]


# ──────────────────────────────────────────────
#  DISPLAY HELPERS
# ──────────────────────────────────────────────
def print_separator():
    print(f"\n{SEPARATOR}\n")


def print_bot(message: str):
    """Print a message attributed to the bot."""
    print(f"\n🤖  {BOT_NAME}:\n   {message}\n")


def print_user_prompt():
    """Print the user input prompt and return stripped input."""
    return input("👤  You: ").strip()


def print_welcome_banner():
    """Print the startup banner."""
    banner = f"""
╔══════════════════════════════════════════════════╗
║       🛒  Welcome to ShopEase Support Chat  🛒    ║
║                                                  ║
║   Your 24/7 automated e-commerce assistant       ║
║   Type 'menu' for topics  |  'exit' to quit      ║
╚══════════════════════════════════════════════════╝
"""
    print(banner)


def format_multi_match(matches: list[dict]) -> str:
    """Format multiple candidate matches for disambiguation."""
    lines = ["I found a few related topics — which one did you mean?\n"]
    for i, m in enumerate(matches, 1):
        lines.append(f"   {i}. {m['faq']['question']}")
    lines.append("\n   (Enter a number, or rephrase your question.)")
    return "\n".join(lines)
