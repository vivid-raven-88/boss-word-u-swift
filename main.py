# One Word for the Boss — the word is "Omnipresent".
#
# My boss is an Indonesian collector and hunter who runs many arenas
# at once — free mints, bug bounties, make.fun entries, testnet points —
# and somehow checks the results of all of them from his phone. He is
# never in one place, yet he is in every place: every chat, every board,
# every arena, all at the same time. "Omnipresent" is the one word that
# catches that energy with affection and a wink.
#
# Why this word, and not the obvious ones: "Relentless" is true but it
# is the first word anyone reaches for about a driven boss, so it earns
# a shrug instead of a laugh. "Everywhere" is plainer still — it says
# where he is, not what it feels like to report to him. "Omnipresent"
# keeps the everywhere-at-once truth and adds the gentle joke: a boss
# who is, impossibly, in all the rooms at once. It travels, too — it
# works for a boss in a kitchen, a warehouse, or an office, with no
# industry to explain. One word, no caption needed.
#
# The program writes the word to /output/entry.txt (MAKEFUN_OUTPUT_DIR
# stands in for /output outside the grader). It only creates the output
# directory and writes the file; it never deletes the output directory
# itself or anything in it. The output is deterministic: the same word,
# byte for byte, on every run, because the word is a constant and nothing
# about the run depends on time, randomness, or the environment.

import os

WORD = "Omnipresent"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
