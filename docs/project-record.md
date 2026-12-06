# Project record

**Signal Garden · Working plan**

Signal Garden is a short pattern-prediction game for a classmate playing between classes. A player studies a repeating sequence, selects the symbol they think comes next, sees whether the answer is correct, and can review the saved attempt later.

## How to play

1. Read the symbols from left to right. The examples show two full repeats of a pattern, followed by a question mark.
2. Look for the shortest group of symbols that repeats.
3. Choose one answer from the labeled symbol buttons. The player chooses the prediction. The game does not choose for them.
4. Submit the prediction once. The game compares it with the next symbol in the repeating pattern.
5. Read the result and explanation, then choose **Try another sequence** to play again.

### Example 1: alternating symbols

**Sequence:** 🌱 Seedling → 🌼 Flower → 🌱 Seedling → 🌼 Flower → ?

The repeating group is **Seedling, Flower**. After Flower, the group starts again, so the next symbol is **🌱 Seedling**.

### Example 2: a three-symbol group

**Sequence:** 🍃 Leaf → 🌼 Flower → 🌿 Herb → 🍃 Leaf → 🌼 Flower → ?

The repeating group is **Leaf, Flower, Herb**. The first two symbols of the group have appeared in the second repeat, so the next symbol is **🌿 Herb**.

### What the result means

- **Correct prediction:** show “Correct” and identify the next symbol, with a short explanation of how the repeating group leads to it.
- **Incorrect prediction:** show “Not quite,” identify the expected symbol, and explain the same pattern without shaming the player.
- In either case, save the sequence, selected prediction, expected symbol, outcome, and time in the signed-in player's history. A retry must not create a duplicate result for the same turn.
- Offer a new sequence after showing the result. Do not mark an answer until the player submits a choice.

The game will use text labels as well as symbols so that color, emoji rendering, or vision are not required to distinguish choices. The examples above explain the planned interaction. The running game and these instructions still need implementation and peer review.

## Concept choice

The alternative was Scene Seed, a private notebook for revising one-sentence game pitches. Signal Garden is the current choice because each prediction has a checkable answer and a short turn that can be tried on paper. A plain sequence worksheet remains a fallback if the garden theme makes the task less clear.

## Working promise

A player can create an account, sign in, complete a prediction, find the saved result in a private dashboard, update their display name or password, and sign out. The first release focuses on one complete account and prediction journey.

The proposed stack is Python, Flask, Jinja, Flask-Login, Flask-WTF, Werkzeug password hashing, and SQLite. The research documentation is built with VitePress and published through GitHub Pages. See the [research notes](./research) and [review log](./review) for source evidence and planned checks.

## Peer review

**Status: planned.** A partner should try the instructions without hints, explain why each example has its answer, select a prediction in the running game when available, and describe the correct and incorrect feedback. Record what confused them and their retry in [issue #3](https://github.com/priyabriya/IS218-Signal-Garden/issues/3). Close the issue only after the updated instructions receive real peer review.
