# Two paper worlds · Even a perfect listener has a problem

[Continuity of choice](../CONTINUITY_OF_CHOICE.md) · Synthetic exploration · 23 December 2026

Here the story gets to pick a fight with the mathematics. A character
says "I want to hear the invitation. Please spare me the sales pitch."
Our first draft gave the character one box to tick for the whole call.

## I. Can better hearing solve this?

Give the imaginary phone an impossible advantage. It knows everything the
caller will say, what the listener wants and when they want it. The listener
cannot be interrupted part way through a call in this toy world. Only two
actions are possible, deliver everything or deliver nothing. A pitch counts
as exposure as soon as it is heard. Each invitation expires immediately.
Each call can contain zero or one of each item.

| Card | Wanted invitation W | Unwanted pitch P | Deliver all | Deliver nothing |
| --- | --- | --- | --- | --- |
| 00 | No | No | Neither loss | Neither loss |
| 01 | No | Yes | Pitch heard | Neither loss |
| 10 | Yes | No | Neither loss | Invitation lost |
| 11 | Yes | Yes | Pitch heard | Invitation lost |

Card 00 is a neutral call. Ignore its interruption cost for this first
question. Let the shares of 00 and 11 each be *m* and the shares of 01
and 10 each be *1/2 − m*. The two totals never move. Half the calls carry
an invitation and half carry a pitch. Only their overlap changes.

**Claim within this world.** For any policy the missed-invitation mass
plus the pitch-exposure mass is at least *m*. Both masses use **all calls**
as denominator. Every mixed card contributes exactly one loss under either
action. Other cards contribute at least zero. Accept 10, refuse 01 and
choose either outcome on the mixed card to attain the bound. Mixing the
two choices at random can trade one loss for the other. It cannot remove
their sum. With different positive costs the cheapest weighted loss is
*m* times the smaller cost. There is no ethical exchange rate implied.

| World | Invitations per 100 | Pitches per 100 | Mixed per 100 | Least total losses per 100 |
| --- | ---: | ---: | ---: | ---: |
| Separate | 50 | 50 | 0 | 0 |
| Partly bundled | 50 | 50 | 25 | 25 |
| Always bundled | 50 | 50 | 50 | 50 |

Take the middle deck. A person who never wants to hear a pitch can receive
at most 25 of the 50 invitations under the rules. Even perfect recognition
leaves the other 25 behind. A service that reports only the fraction of
pitches stopped can score 100% in every world.

### Break it deliberately

Let the caller send the invitation separately before speaking. Suppose
a fraction *q* of mixed calls separate in time. On failure retain the
original whole-call choice. Assume no other change. The lower bound becomes
*m(1 − q)* and *m* requests per call were made if all mixed calls were
queried. With *m = 1/4* and *q = 1/2* that saves one loss per eight calls.
If the request also costs *c* loss-equivalents per attempt, the net
improvement is *m(q − c)* under this artificial weighting. It can be
negative. With a pitch already heard, separation is too late to undo it.

Now break the advantage without pricing attention. Suppose the separate
route also delays a fraction *d* of invitation-only calls past their
deadline. The gain over the best whole-call sum becomes
*mq − (1/2 − m)d*. At *m = 1/4* and *q = d = 1/2* the gain vanishes.
One group can still be worse off. Report each loss and each person's
experience, even when the arithmetic cancels.

This is an action constraint. The [shop example](../CHOICE_METHODS.md)
has an information constraint. In that example an additional clue can
help. Here adding a clue to perfect knowledge buys nothing. Real callers
can change subject, misstate their purpose, leave messages, call twice,
or accept a polite boundary. Any of those can change the model. The least
ambitious alternative might be asking a shop to keep offers off its
service calls.

## II. Where did the song go?

Draw eight squares. Two are occupied by interruptions. A tune needs
three consecutive free squares to get started. It can start at any of
six positions. A viable start is a possibility, even if nobody starts.
The musician can write only one tune in this question.

- Put both interruptions at the beginning. Six squares remain in one
  stretch. Four starts work.
- Put them in positions three and six. Six squares remain. No start works.

For a run of *r* free squares the number of viable starts for a phrase
of length *k* is *max(0, r − k + 1)*. Add across runs. For *k = 1*
every placement ties. A bookmark that allows costless resumption after
any square can also abolish the difference for completing one tune.
If the musician needs a particular start, bunching interruptions at
that very moment could be the worst choice.

**A second trap.** A diary of time to finish a started tune might look
excellent on days when the hard tunes never get started. Ask about abandoned
possibilities without requiring anyone to list the ideas they never had.
For example, provide a known opening to try something new in a story.
Leave unknown real-world opportunities unknown.

## Reproduce both enumerations

From the repository root on a POSIX shell with Python 3.11 or later, after
reviewing the code, run the single Python block below with this command.

```sh
sed -n '/^```python$/,/^```$/{/^```/d;p;}' docs/research/choice/04_PAPER_WORLDS.md | python3 -
```

```python
from fractions import Fraction as F
from itertools import combinations, product

cards = list(product((0, 1), repeat=2))
policies = list(product((0, 1), repeat=len(cards)))
assert len(policies) == 16

for m in (F(0), F(1, 4), F(1, 2)):
    a = F(1, 2) - m
    weights = (m, a, a, m)
    assert sum(weights) == 1
    assert all(sum(w * card[j] for w, card in zip(weights, cards)) == F(1, 2)
               for j in (0, 1))
    pairs = set()
    for policy in policies:
        rows = list(zip(weights, cards, policy))
        missed = sum(w * invitation * (1 - send)
                     for w, (invitation, pitch), send in rows)
        exposed = sum(w * pitch * send
                      for w, (invitation, pitch), send in rows)
        pairs.add((missed, exposed))
    best = min(lost + heard for lost, heard in pairs)
    assert best == m
    assert (0, m) in pairs and (m, 0) in pairs
    assert min(lost for lost, heard in pairs if not heard) == m
    print("mixed", m, "minimum", best)

m, q, d = F(1, 4), F(1, 2), F(1, 2)
assert m * (1 - q) == F(1, 8)
assert m * q - (F(1, 2) - m) * d == 0

def starts(busy, k):
    return sum(set(busy).isdisjoint(range(i, i + k))
               for i in range(1, 10 - k))

placements = list(combinations(range(1, 9), 2))
assert len(placements) == 28
assert {starts(b, 1) for b in placements} == {6}
assert starts((1, 2), 3) == 4 and starts((3, 6), 3) == 0
counts = [starts(b, 3) for b in placements]
assert (min(counts), max(counts)) == (0, 4)
print("placements", len(counts), "starts", min(counts), "to", max(counts))
```

Expected lines for each interpreter are `mixed 0 minimum 0`,
`mixed 1/4 minimum 1/4`, `mixed 1/2 minimum 1/2` and
`placements 28 starts 0 to 4`. The enumeration covers deterministic
mappings from card type to action and every pair of distinct occupied
squares. No data are sampled. The separation examples are arithmetic
checks. The assumptions, including the three-square threshold, are
invented for inspection. No human performance or prevalence follows.
