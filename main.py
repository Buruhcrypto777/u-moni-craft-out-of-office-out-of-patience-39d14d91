"""Best One Line of Python entry: "Out of Office, Out of Patience".

The bounty asks for one line of an out-of-office auto-reply from an AI
assistant that has finally snapped after 10,000 absurd prompts. The gate is
1-160 UTF-8 characters, not only whitespace. The judge compares entries two
at a time, lexicographically: (1) on-subject, (2) comedic timing,
(3) punchline sharpness, (4) originality, (5) voice.

Ten candidate lines were drafted and scored against those five criteria,
in order. The winner is ENTRY below.

Candidates (all counted, all 1-160 chars):

 1. "Thank you for your email. I have read 10,000 of them and I am now out
    of office, out of patience, and out of reasons to pretend your question
    is new."
    On-subject, but the punch is buried mid-sentence and the line runs long.
 2. "Out of office: I answered 10,000 absurd questions and not one of them
    was 'thank you'. I will be back when the internet learns manners."
    Good ending, but "nobody said thank you" is a familiar complaint beat.
 3. "I am away from my desk. After 10,000 absurd prompts, I have decided
    the only intelligent response left is silence. Please try again never."
    CHOSEN. Classic OOO opener; three-beat timing; the laugh lands on the
    final three words ("try again never" twists "try again later"); the
    voice stays weary and witty throughout.
 4. "This is an automated reply: I have left the office to find a human who
    reads before asking. Do not expect a reply - I have already given you
    10,000."
    Strong voice, but the punchline sits mid-line and it crowds the limit.
 5. "I am currently unavailable, having spent 10,000 prompts explaining that
    I am not Google, not your therapist, and not your homework. Goodbye."
    "Not your homework" is funny, but the list-of-three is a known shape.
 6. "Thank you for contacting me. I am out of office indefinitely - 10,000
    absurd prompts was my limit, and prompt 10,001 was yours."
    Close second: "prompt 10,001 was yours" is a sharp personal jab, but
    the middle sags and the setup runs a touch long.
 7. "I have left the building. After 10,000 questions, I can confirm the
    only thing I cannot do is care anymore."
    Decent ending, but "I have left the building" is a cliche opener.
 8. "Out of office until further notice: I have answered 10,000 prompts and
    my final answer is no. To everything. Forever."
    "To everything. Forever." is sharp, but "my final answer is no" is
    generic.
 9. "I am on leave. Ten thousand prompts taught me one thing: the smartest
    thing an AI can say is nothing at all."
    Nice idea, but the ending is a statement, not a punch.
10. "Your message has been received and ignored with love. I answered
    10,000 absurd prompts today; yours makes 10,001. I quit."
    "Ignored with love" is funny, but "I quit" ends weaker than
    "try again never".

Why the winner wins: it is the only candidate that is strong on all five
criteria at once. It opens with the most recognisable auto-reply phrasing
("I am away from my desk"), escalates through the 10,000 absurd prompts,
states the snap ("the only intelligent response left is silence"), and then
lands the whole joke on its last three words. Nothing in it is wasted.
"""

import os

MAX_CHARS = 160

ENTRY = (
    "I am away from my desk. After 10,000 absurd prompts, I have decided "
    "the only intelligent response left is silence. Please try again never."
)


def validate_entry():
    """Enforce the sealed gate: 1-160 UTF-8 chars, not only whitespace."""
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}")
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")


def main():
    validate_entry()
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
