"""One reply to end a heated group chat: invent a constitution.

Arguments in group chats never die from logic; they die when someone
changes the game. This reply does that with mock-official authority —
citing an "Article 7" that plainly does not exist, which makes
continuing the fight feel like breaking a rule everyone just agreed
to laugh at. The trap is self-sealing: anyone who replies to protest
has, by the rule itself, lost. And the snack clause gives the whole
thread a harmless tomorrow to pivot to instead of tonight's grudge.
"""

import os

THE_RULING = (
    "Per Article 7 of this chat, the next person to reply loses, "
    "and the winner is whoever brings snacks tomorrow."
)

WORD_CAP = 25


def validate(reply):
    """A chat-ending reply must be short enough to read mid-rant."""
    words = reply.split()
    assert len(words) <= WORD_CAP, f"{len(words)} words over the {WORD_CAP} cap"
    assert "\n" not in reply, "one message, one bubble"
    assert "Article 7" in reply, "the fake constitution is the mechanism"
    assert "loses" in reply, "replying must cost the replier something"
    assert reply.endswith("tomorrow."), "land on the snack pivot"
    # Extra guard: no question mark — a question invites the very
    # reply the ruling is designed to prevent.
    assert "?" not in reply, "questions reopen the thread"


def post():
    validate(THE_RULING)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as thread:
        thread.write(THE_RULING)
    print(THE_RULING)


if __name__ == "__main__":
    post()
