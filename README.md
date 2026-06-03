# 🛒 ShopEase FAQ Chatbot

A terminal-based interactive FAQ chatbot for **ShopEase**, a fictional e-commerce platform. Built with pure Python (stdlib only — no external packages required).

---

## 📁 Project Structure

```
faq-chatbot/
│
├── chatbot.py       # Main chatbot logic & chat loop
├── responses.py     # All Q&A pairs / response bank (17 FAQs)
├── utils.py         # Helper functions (input cleaning, matching, display)
└── README.md        # Project documentation (this file)
```

---

## ✨ Features

| Feature | Details |
|---|---|
| **17 FAQ topics** | Orders, returns, refunds, payments, shipping, account, coupons & more |
| **Fuzzy matching** | Handles typos and paraphrased questions via `difflib.SequenceMatcher` |
| **Keyword scoring** | Multi-signal scoring: exact substring → token overlap → fuzzy similarity |
| **Disambiguation** | When 2-3 topics match, user picks from a numbered list |
| **Graceful fallback** | Unknown questions get a helpful "here's what I can do" response |
| **Special intents** | Greetings, goodbyes, and `menu` command handled separately |
| **Input normalisation** | Lowercasing, accent removal, punctuation stripping, whitespace collapse |
| **Zero dependencies** | Only Python standard library used |

---

## 🚀 Getting Started

### Requirements
- Python 3.10 or higher (uses `str | None` union syntax)

### Run the chatbot

```bash
cd faq-chatbot
python chatbot.py
```

---

## 💬 Example Session

```
╔══════════════════════════════════════════════════╗
║       🛒  Welcome to ShopEase Support Chat  🛒    ║
║   Type 'menu' for topics  |  'exit' to quit      ║
╚══════════════════════════════════════════════════╝

🤖  ShopEase Bot:
   👋 Hello! Welcome to ShopEase Support! ...

👤  You: where is my order
🤖  ShopEase Bot:
   📦 To track your order: ...

👤  You: i want to return something
🤖  ShopEase Bot:
   🔄 ShopEase Return Policy: ...

👤  You: menu
🤖  ShopEase Bot:
   📋 Here's what I can help you with: ...

👤  You: exit
🤖  ShopEase Bot:
   👋 Thanks for chatting with ShopEase Support! ...
```

---

## 📚 FAQ Topics Covered

1. How do I track my order?
2. Can I cancel my order?
3. What is your return policy?
4. How long does a refund take?
5. What payment methods do you accept?
6. How long does delivery take?
7. What are the delivery charges?
8. Can I change my delivery address?
9. How do I create an account?
10. I forgot my password. How do I reset it?
11. How do I apply a discount coupon?
12. I received a damaged or wrong item. What should I do?
13. How do I add items to my wishlist?
14. What is ShopEase Plus?
15. How do I contact customer support?
16. How do I get an invoice for my order?
17. Can I get notified when an out-of-stock item is available?

---

## 🏗️ Architecture

```
User Input
    │
    ▼
clean_input()          ← lowercase, remove punctuation, normalise unicode
    │
    ▼
detect_special_intent() ← greeting / goodbye / menu
    │  (if no special intent)
    ▼
find_best_matches()    ← keyword score + fuzzy match against all 17 FAQs
    │
    ├─ 0 matches  →  FALLBACK_RESPONSE
    ├─ 1 match (high confidence)  →  Direct answer
    ├─ 1 match (low confidence)   →  Answer with caveat
    └─ 2-3 matches  →  Disambiguation menu → user picks → answer
```

---

## 🔧 Customisation

**Add a new FAQ** — edit `responses.py`, append to `FAQ_DATABASE`:
```python
{
    "id": "my_new_topic",
    "keywords": ["keyword1", "keyword phrase 2"],
    "question": "What is my new FAQ?",
    "answer": "Here is the answer to my new FAQ.",
},
```

**Tune matching sensitivity** — edit `utils.py`:
```python
SIMILARITY_THRESHOLD = 0.45   # lower = more matches (noisier)
HIGH_CONFIDENCE      = 0.75   # lower = fewer disambiguation prompts
```

---

## 📄 License

MIT License — free to use and modify.
