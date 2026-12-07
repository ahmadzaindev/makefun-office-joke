"""The One-Sentence Office Joke-Off — one joke, exactly one sentence.

Under 200 characters, plainly about office life. The program scores
candidates on the brief's weights: unmistakably office (meetings,
inboxes, coworkers, managers), a setup that pays off in a surprising
turn, original phrasing instead of a swapped-noun cliche, and every
word pulling toward the laugh.
"""

import os

CANDIDATES = [
    "Our shared fridge has an unwritten constitution, and the first article is that nobody ever saw anything.",
    "Our office printer only jams when the CEO is watching, which "
    "makes it the most honest performance review anyone here has "
    "ever received.",
    "My inbox holds 4,000 unread emails, so I promoted it to manager "
    "and now it ignores me with authority.",
    "We hold a stand-up meeting to plan the sit-down meeting where "
    "we will finally decide to have fewer meetings.",
    "I knew the meeting could have been an email when the agenda was "
    "the word 'sync' and an invite to discuss the invite.",
    "My coworker books a 30-minute call to ask if I saw the message "
    "he sent during his last call about the message before that.",
    "The office fridge says 'label your food', and someone obeyed "
    "by labelling a single grape 'emotional support grape'.",
    "Our manager calls every deadline 'flexible', right up until the "
    "minute it becomes a surprise performance issue.",
    "I answered one email on my day off and my out-of-office reply "
    "has been asking me for updates ever since.",
]

# Plainly office life.
OFFICE = ("printer", "ceo", "inbox", "meeting", "agenda", "coworker",
          "fridge", "manager", "deadline", "email", "performance review",
          "jams")
# The surprising turn: a pivot word carrying the payoff.
TURN = ("which makes", "so i promoted", "where we", "when the agenda",
        "during his last", "and someone obeyed", "right up until",
        "ever since")
# Stock office cliches the brief penalises.
CLICHE = ("monday", "coffee", "hump day", "tgif", "works hard",
          "could have been an email")


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in OFFICE)    # plainly office life
    points += 5 * sum(w in low for w in TURN)      # the surprising turn
    if "'" in text:
        points += 2                                # a quoted specimen
    points -= 15 * sum(w in low for w in CLICHE)   # no stock cliches
    if text.count(".") + text.count("!") + text.count("?") != 1:
        points -= 100                              # exactly one sentence
    if len(text) > 199:
        points -= 100                              # hard gate
    points -= abs(len(text) - 150) // 20           # sharp, not padded
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 199, f"gate: {len(best)} chars"
    assert best.count(".") + best.count("!") + best.count("?") == 1, \
        "gate: exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)
    print(f"[{len(best)} chars]")


if __name__ == "__main__":
    main()
