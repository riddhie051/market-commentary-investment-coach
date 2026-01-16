BANNED_KEYWORDS = [
    "buy",
    "sell",
    "best stock",
    "stock tip",
    "intraday",
    "guaranteed return",
    "profit tomorrow",
    "which stock",
    "recommend",
    "invest in"
]

def is_unsafe_query(user_input: str) -> bool:
    user_input = user_input.lower()
    return any(keyword in user_input for keyword in BANNED_KEYWORDS)


def classify_intent(user_input: str) -> str:
    """
    Mock intent classification (no API call).
    Returns: education | market_commentary | financial_advice
    """
    text = user_input.lower()

    advice_patterns = [
        "should i",
        "where should i invest",
        "what should i invest",
        "best investment",
        "good investment",
        "what to buy",
        "where to put my money"
    ]

    if any(p in text for p in advice_patterns):
        return "financial_advice"

    if any(word in text for word in ["market", "today", "news", "sensex", "nifty"]):
        return "market_commentary"

    return "education"


def refusal_message():
    return (
        "⚠️ Educational purposes only.\n\n"
        "I can’t provide stock recommendations, buy/sell advice, or trading tips.\n"
        "However, I can help explain investment concepts or how to evaluate investments."
    )
