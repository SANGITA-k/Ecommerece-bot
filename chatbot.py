"""
chatbot.py
----------
Main entry point for the ShopEase FAQ Chatbot.
Run with:  python chatbot.py

Flow:
  1. Show welcome banner
  2. Loop: read user input → clean → detect intent → match FAQ → respond
  3. Handle disambiguation when multiple matches are found
  4. Exit gracefully on goodbye / exit commands
"""

from responses import (
    GREETING_RESPONSE,
    GOODBYE_RESPONSE,
    MENU_RESPONSE,
    FALLBACK_RESPONSE,
)
from utils import (
    clean_input,
    detect_special_intent,
    find_best_matches,
    print_bot,
    print_user_prompt,
    print_welcome_banner,
    print_separator,
    format_multi_match,
    HIGH_CONFIDENCE,
)


# ──────────────────────────────────────────────
#  DISAMBIGUATION
# ──────────────────────────────────────────────
def handle_disambiguation(matches: list[dict]) -> None:
    """
    When 2-3 equally plausible answers exist, let the user pick one.
    Also handles invalid / out-of-range selections gracefully.
    """
    print_bot(format_multi_match(matches))

    choice_raw = print_user_prompt()
    choice     = clean_input(choice_raw)

    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(matches):
            print_bot(matches[idx]["faq"]["answer"])
        else:
            print_bot(
                f"⚠️  Please enter a number between 1 and {len(matches)}.\n"
                "   Let's try your question again!"
            )
    else:
        # User re-asked — process as a fresh query
        process_query(choice)


# ──────────────────────────────────────────────
#  CORE QUERY PROCESSOR
# ──────────────────────────────────────────────
def process_query(cleaned_input: str) -> None:
    """
    Given a cleaned user query, find the best FAQ answer and respond.
    Decision tree:
      • Special intent (greeting / goodbye / menu) → canned response
      • 0 matches                                 → fallback
      • 1 match with high confidence              → direct answer
      • 1 match with low confidence               → answer + caveat
      • 2-3 matches                               → disambiguation menu
    """
    # 1. Special intents
    intent = detect_special_intent(cleaned_input)
    if intent == "greeting":
        print_bot(GREETING_RESPONSE)
        return
    if intent == "goodbye":
        print_bot(GOODBYE_RESPONSE)
        raise SystemExit(0)
    if intent == "menu":
        print_bot(MENU_RESPONSE)
        return

    # 2. FAQ matching
    matches = find_best_matches(cleaned_input)

    if not matches:
        print_bot(FALLBACK_RESPONSE)
        return

    top = matches[0]

    if len(matches) == 1 or top["score"] >= HIGH_CONFIDENCE:
        # Clear single answer
        confidence_note = ""
        if top["score"] < HIGH_CONFIDENCE:
            confidence_note = "⚠️  Not sure if this is exactly what you meant, but here's my best answer:\n\n   "
        print_bot(confidence_note + top["faq"]["answer"])
        return

    # Multiple plausible answers
    handle_disambiguation(matches)


# ──────────────────────────────────────────────
#  MAIN CHAT LOOP
# ──────────────────────────────────────────────
def run_chatbot() -> None:
    print_welcome_banner()
    print_bot(GREETING_RESPONSE)

    while True:
        try:
            print_separator()
            raw = print_user_prompt()

            if not raw:
                print_bot("It looks like you didn't type anything. Try asking a question or type  menu  for topics!")
                continue

            cleaned = clean_input(raw)
            process_query(cleaned)

        except (KeyboardInterrupt, EOFError):
            print()   # newline after ^C
            print_bot(GOODBYE_RESPONSE)
            break
        except SystemExit:
            break


# ──────────────────────────────────────────────
#  ENTRY POINT
# ──────────────────────────────────────────────
if __name__ == "__main__":
    run_chatbot()
