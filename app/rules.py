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

LEVELS = {
    1: {
        "name": "level-1",
        "title": "First Light",
        "difficulty": "Warm-up",
        "symbols": ("seedling", "flower", "seedling", "flower"),
        "answer": "seedling",
        "clue": "A two-symbol rhythm repeats. After Flower, the sequence starts again.",
    },
    2: {
        "name": "level-2",
        "title": "Three Beat Bloom",
        "difficulty": "Growing",
        "symbols": ("leaf", "flower", "herb", "leaf", "flower"),
        "answer": "herb",
        "clue": "Watch for a group of three. The second pass has started with Leaf, Flower.",
    },
    3: {
        "name": "level-3",
        "title": "Double Echo",
        "difficulty": "Night Garden",
        "symbols": ("seedling", "seedling", "flower", "seedling", "seedling", "flower"),
        "answer": "seedling",
        "clue": "The repeating group has three beats. Notice which symbol appears twice before Flower.",
    },
}


def evaluate(guess, expected):
    if guess not in SYMBOLS or expected not in SYMBOLS:
        raise ValueError("Unknown symbol")
    return guess == expected
