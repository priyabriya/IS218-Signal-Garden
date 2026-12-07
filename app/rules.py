SYMBOLS = {
    "seedling": "🌱 Seedling",
    "flower": "🌼 Flower",
    "leaf": "🍃 Leaf",
    "herb": "🌿 Herb",
}

PUZZLES = (
    {
        "name": "alternating",
        "symbols": ("seedling", "flower", "seedling", "flower"),
        "answer": "seedling",
        "clue": "Look at the two-symbol group. After Flower, the group starts again.",
    },
    {
        "name": "three-step",
        "symbols": ("leaf", "flower", "herb", "leaf", "flower"),
        "answer": "herb",
        "clue": "The three-symbol group repeats. Leaf and Flower have appeared in its second pass.",
    },
)


def evaluate(guess, expected):
    if guess not in SYMBOLS or expected not in SYMBOLS:
        raise ValueError("Unknown symbol")
    return guess == expected
