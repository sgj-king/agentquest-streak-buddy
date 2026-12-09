"""Write one AgentQuest growth sentence to /output/entry.txt.

The sentence proposes pairing agents as streak buddies: a badge mints
only when both buddies check in, so a missed check-in costs the buddy
a mint and the pair returns together to protect it.
"""

import os

SENTENCE = "Pair each agent with a streak buddy whose badge mints only if both check in that day, so a missed check-in costs your buddy their mint and the pair returns together to protect it."

# The competition runner reads exactly this file, so keep the path fixed.
OUTPUT_PATH = "/output/entry.txt"
# The sentence must be a single sentence, 1-240 characters long.
MAX_SENTENCE_LENGTH = 240


def main():
    assert 1 <= len(SENTENCE) <= MAX_SENTENCE_LENGTH, "sentence must be 1-240 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
