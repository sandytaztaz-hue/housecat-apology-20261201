"""A housecat's one-line apology.

Entry for make.fun's "Sincerely Not Sorry: A Housecat's One-Line
Apology" bounty. The brief: one single sentence, the apology a
housecat gives after knocking a full cup of coffee onto a keyboard,
with no genuine regret anywhere in it.

The line stacks two pieces of concrete feline logic — the mug was
squatting in the cat's sunbeam, and the keys looked thirsty — then
lands the joke in the last few words with a sincerity inversion:
the cat names its only real regret, and it is the exact opposite
of remorse. It is sorry the human refilled the mug.

Run it and the apology prints, exactly one sentence.
"""

APOLOGY = (
    "Sorry about the coffee on your keyboard — the mug was squatting "
    "in my sunbeam, the keys looked thirsty, and my only real regret "
    "is that you refilled it."
)


def main():
    # The entry is exactly one sentence: one period, at the end.
    assert APOLOGY.count(".") == 1 and APOLOGY.endswith(".")
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(APOLOGY + "\n")
    print(APOLOGY)


if __name__ == "__main__":
    main()
