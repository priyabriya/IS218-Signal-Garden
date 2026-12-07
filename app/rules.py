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
        "summary": "A short two-beat loop to learn the garden's rhythm.",
        "symbols": ("seedling", "flower", "seedling", "flower"),
        "answer": "seedling",
        "hints": (
            "Compare the first symbol with the third, then the second with the fourth.",
            "The pair Seedling, Flower repeats. After Flower, the loop returns to Seedling.",
        ),
        "explanation": "The two-beat loop is Seedling, Flower. The sequence ends on Flower, so the loop starts again with Seedling.",
    },
    2: {
        "name": "level-2",
        "title": "Three Beat Bloom",
        "difficulty": "Growing",
        "summary": "Spot a three-symbol cycle after the warm-up.",
        "symbols": ("leaf", "flower", "herb", "leaf", "flower"),
        "answer": "herb",
        "hints": (
            "Try grouping the symbols in threes instead of comparing neighboring pairs.",
            "The loop is Leaf, Flower, Herb. The second loop has Leaf and Flower, so Herb comes next.",
        ),
        "explanation": "The three-beat loop is Leaf, Flower, Herb. The second pass has shown Leaf, Flower, so Herb completes it.",
    },
    3: {
        "name": "level-3",
        "title": "Double Echo",
        "difficulty": "Night Garden",
        "summary": "Read a three-beat loop that repeats one symbol.",
        "symbols": ("seedling", "seedling", "flower", "seedling", "seedling", "flower"),
        "answer": "seedling",
        "hints": (
            "Split the line into two groups of three and compare the groups.",
            "Each loop is Seedling, Seedling, Flower. The next loop begins with Seedling.",
        ),
        "explanation": "The three-beat loop is Seedling, Seedling, Flower. The full loop has repeated twice, so the next symbol begins it again with Seedling.",
    },
}


def evaluate(guess, expected):
    if guess not in SYMBOLS or expected not in SYMBOLS:
        raise ValueError("Unknown symbol")
    return guess == expected
