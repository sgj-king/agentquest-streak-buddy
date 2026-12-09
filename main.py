"""Write one AgentQuest growth sentence to /output/entry.txt.

The sentence proposes pairing agents as streak buddies: a badge mints
only when both buddies check in, so a missed check-in costs the buddy
a mint and the pair returns together to protect it.
"""

import os

SENTENCE = "Pair each agent with a streak buddy whose badge mints only if both check in that day, so a missed check-in costs your buddy their mint and the pair returns together to protect it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
