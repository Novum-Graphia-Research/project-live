# All 27 ways to ruin lunch

[Who Regulates the Regulators?](README.md) · Reproducible pencil game

Three offices each choose one of three ten-minute slots. Preferred slots
are fixed before play. Each office earns one local point for getting its
preferred slot. It can always book that slot. The resident has one line.
A booking earns the point even if nobody gets through. That last assumption
is deliberately unflattering to our proposed measure of success.

In the private version one conversation can be completed in each occupied
slot. The number of missed conversations is three minus the number of
distinct slots. Misses have equal weight, rescheduling is free within the
window and the person wants all three. No communication between offices
is needed for the local optimum. Each simply chooses its favourite.

## Give each office the keys to the town

Let each keep its own point and subtract a price *p* per missed conversation
anywhere. One office at a time gets the power to choose the entire schedule.
Ask if there exists **one** schedule every office strictly prefers to the
original. The exercise explicitly changes the objective. It cannot show
that a real office would adopt that objective.

All offices prefer noon. The schedule 000 gives everyone 1 − 2p.
Schedule 012 gives one office 1 and two offices 0. Unanimity requires
*p > 1/2*. At equality two offices are indifferent. Any schedule still
missing one call costs at least one mover a point for just one saved
call. It cannot improve that threshold. With preferences 001 there is
only one miss to rescue, so the threshold rises to *p > 1*. With 012
there is no miss and no possible strict improvement.

The number of offices stays fixed. The willingness to reject their joint
product changes with the cost they attach to somebody else's missed call.
Merely showing them the result under the original local score changes
nothing.

## Reverse two assumptions

**A common fact.** Suppose a single authorised answer satisfies all three
offices if they meet together. Every occupied slot now costs the resident
one conversation and there are no misses. At 000 all offices get their
point and the resident speaks once. A rule requiring distinct slots
triples that work. This world assumes willing sharing and identical needs.
Repeating a private question is a different world.

**A fourth appointment.** Give the reviewer a distinct compulsory call
in the same three slots. At least one of the four calls must fail.
A reviewer who rearranges requests behind the scenes can avoid that
cost. With a fourth slot even a separate meeting can fit. Capacity,
privacy and which tasks can be combined do the work here.

## Run it

From the repository root, inspect the Python block, then extract it
with a POSIX shell and run it using Python 3.11 or later.

```sh
sed -n '/^```python$/,/^```$/{/^```/d;p;}' docs/research/regulators/THE_TOWN.md | python3 -
```

```python
from fractions import Fraction as F
from itertools import product

schedules = list(product(range(3), repeat=3))

def missed(s):
    return len(s) - len(set(s))

def votes(s, preferred, price):
    return tuple(int(a == b) - price * missed(s)
                 for a, b in zip(s, preferred, strict=True))

def winners(preferred, price):
    old = votes(preferred, preferred, price)
    return [s for s in schedules
            if all(x > y for x, y in zip(votes(s, preferred, price),
                                         old, strict=True))]

assert len(schedules) == 27
for d in range(3):
    print("misses", d, "schedules", sum(missed(s) == d for s in schedules))

for price in (0, F(1, 2), F(3, 4), 1, 2):
    count = 0
    for preferred in schedules:
        found = winners(preferred, price)
        assert bool(found) == (price * missed(preferred) > 1)
        count += bool(found)
    print("price", price, "reversible profiles", count)

assert len(winners((0, 0, 0), F(3, 4))) == 6
assert len(set((0, 0, 0))) == 1 and len(set((0, 1, 2))) == 3
for slots in (3, 4):
    print("four calls", slots, "slots", "minimum misses",
          min(missed(s) for s in product(range(slots), repeat=4)))
```

There are 6, 18 and 3 schedules with zero, one and two misses. Out of
27 possible preference profiles, the counts with a unanimously preferred
alternative at the five prices are 0, 0, 3, 3 and 21. Four calls leave
at least one miss in three slots and none in four. Enumeration counts
possibilities. It assigns no frequency to real preferences.

Try a nastier objection. Give each office a point only upon successful
completion. Then the original three-way clash **cannot** be three local
successes. Anyone claiming the story proves three well-functioning
institutions owes us an independent definition of functioning well.
