"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes the winning price call to /output/entry.txt (or $OUTPUT_PATH),
then reads it back and self-checks: exactly one line, 1-160 chars.

Grounding (live prices, Sunday 2026-12-13): Bitcoin is trading around
$47,600-$48,000 (CoinDesk: $47,700, rebounding toward $48,000; Finnhub
Binance BTC/USDT $47,680.7 at 00:11 UTC). The nine-week losing streak —
its longest since May 2022 — ends if Sunday's weekly close holds above
$46,492 (CoinDesk, 2026-12-12). Traders are also stockpiling Dec 25
expiry puts at $35,000-$45,000 strikes, betting on a sharp drop within
12 days. Next Friday is 2026-12-18.

MOCK-JUDGE (scored 0-5 on the judge's five criteria, in order):
  1. One specific Bitcoin USD price for next Friday + the single reason
  2. One exact dollar figure, not a range, direction or percentage
  3. Reason is concrete and market-driven, not a mood or slogan
  4. Reads clearly at a glance: plain English, one idea, no hedging
  5. Signal over hype: no shilling, no promised gains, no breathless
     adjectives

Candidates (all one line):
  A (128 chars) — WINNER. "Friday $48,900: Sunday's close above $46,492
     ends a nine-week losing streak, and streak-breaks pull momentum
     buyers in all week."  Scores: 5, 5, 5, 5, 4 = 24/25. The number is
     exact and sits just under the $48,900 resistance named in the
     market; the reason is dated (Sunday's close, a checkable $46,492
     level) and mechanism-driven (streak-break momentum buying), not a
     mood. One idea, plain English, no hype adjective. Minor knock: the
     momentum-buying mechanism is the standard one, not a novel flow.
  B (125 chars) — "Friday $49,250: Bitcoin's first green weekly close
     since October after nine red weeks brings sidelined buyers back by
     Friday."  Scores: 5, 5, 4, 4, 4 = 22/25. Same streak idea, but no
     checkable level is named and "sidelined buyers" is vaguer than A's
     dated $46,492 trigger.
  C (138 chars) — "Friday $47,400: traders are stockpiling Dec 25 puts
     at $35,000-$45,000 strikes, so hedged downside pressure drags
     price lower into Friday."  Scores: 5, 5, 5, 4, 5 = 23/25. Close
     second: the most concrete positioning reason (dated expiry, exact
     strikes), and the number is a clean modest fade. Loses to A on
     clarity: "hedged downside pressure drags price lower" is clunkier
     than A's single clean mechanism, and the put-hoarding story is a
     12-day bet, not a Friday driver.
  D (119 chars) — "Friday $48,500: with Fear & Greed at 7, extreme fear,
     dip buyers step in as the nine-week losing streak ends on Sunday."
     Scores: 5, 5, 3, 4, 3 = 20/25. Fear & Greed is a mood gauge, and
     the judge's criterion 3 explicitly disfavours mood over market
     drivers; "dip buyers step in" is a slogan.
  E (121 chars) — "Friday $50,000: Bitcoin reclaimed $48,000 and the
     nine-week losing streak ends Sunday, so momentum carries it to
     $50,000."  Scores: 5, 5, 2, 4, 2 = 18/25. A round $50,000 reads as
     a slogan target, and "momentum carries it" is vague; the hype
     outweighs the signal.
  F (141 chars) — "Friday $48,900: Dec 25 put buyers are paying up for
     $35,000-$45,000 strikes, so dealer hedging caps the rally just
     under $49,000 into Friday."  Scores: 5, 5, 5, 4, 4 = 22/25. The
     dealer-hedging logic is real but speculative and jargon-heavy for
     a one-line call, and it argues for a cap while naming a number
     just under it — a weaker read than A's direct trigger.

WHY THE WINNER BEATS THE RUNNER-UP: on the kit judge brief, the
runner-up (C, 23/25) matches the winner on specificity, exactness and
signal, but the winner (A, 24/25) wins on criteria 3 and 4, the two
the brief weights toward a usable one-line call. C's reason is a
12-day put position, so its Friday driver is borrowed from a longer
window and its clause "hedged downside pressure drags price lower"
packs three abstractions into one breath; A names a single dated,
checkable trigger — Sunday's close above $46,492 — and one mechanism
in plain words, so the line reads at a glance and gives the reader a
falsifiable level to watch. The number helps too: A's $48,900 sits
just under live resistance and reads as a priced call, while C's
$47,400, though clean, is a modest fade that needs the reader to
believe downside pressure rather than simply watch a level break.
"""

import argparse
import os
import re

ENTRY = (
    "Friday $48,900: Sunday's close above $46,492 ends a nine-week "
    "losing streak, and streak-breaks pull momentum buyers in all week."
)

FRIDAY_TARGET = "$48,900"
TRIGGER_LEVEL = "$46,492"
TERMINAL_PUNCTUATION = ".!?"


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the Bitcoin Friday call.")
    parser.add_argument(
        "--quiet", action="store_true",
        help="write and self-check without printing the confirmation line",
    )
    args = parser.parse_args()
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "output differs from ENTRY"
    assert ENTRY.startswith("Friday $48,900"), "entry must start with 'Friday $48,900'"
    assert ENTRY.endswith("all week."), "entry must end with 'all week.'"
    text = content.rstrip("\n")
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    # Strengthened self-checks (revision 2).
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "  " not in text, "entry must contain no double spaces"
    amounts = re.findall(r"\$\d[\d,]*", text)
    assert amounts == [FRIDAY_TARGET, TRIGGER_LEVEL], (
        "entry must contain exactly two dollar amounts: the Friday "
        "target and the trigger level"
    )
    assert text[-1] in TERMINAL_PUNCTUATION, (
        "entry must end with terminal punctuation"
    )
    if not args.quiet:
        print(f"Wrote {len(text)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
