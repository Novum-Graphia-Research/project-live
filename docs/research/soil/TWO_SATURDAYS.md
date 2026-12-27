# Two Saturdays

[Studying the Soil](../STUDYING_THE_SOIL.md) · A synthetic comparison

On the second Saturday, who could sit down together again? Suppose the
organiser can see the number of openings and minutes offered each week.
How much of the answer is already in that record?

## Make a timetable

There are two 20-minute slots each Saturday, early and late. Each has one
host and room for one visitor. Each person can make exactly one slot.
Nobody has to attend, prepare a question or produce anything. Both hosts
can offer the same guided introduction. The material is fictional and
available in either slot. In this example there is no contact outside the
sessions.

On the first Saturday visitor A and host X are available early, visitor B
and host Y late. On the second Saturday the two visitors either keep or
exchange slots. Independently, the two hosts keep or exchange slots.

For each visitor, write down the host available to them on each day. Count
a repeat opportunity if the two names match, even if the visitor stays
home. Count distinct visitor–host pairs across both days separately.

| Visitors on day two | Hosts on day two | Available pairs on day two | Visitors who could meet the same host again | Distinct pairs across both days |
| --- | --- | --- | --- | --- |
| Keep | Keep | AX, BY | 2 | 2 |
| Keep | Exchange | AY, BX | 0 | 4 |
| Exchange | Keep | BX, AY | 0 | 4 |
| Exchange | Exchange | BY, AX | 2 | 2 |

Every row offers four slots and 80 minutes of host time across the two
days. Keeping the host timetable fixed gives both visitors a repeat
opportunity in the first case and neither in the third. Changing the host
timetable reverses both answers. Across equal numbers of groups with each
visitor pattern, either host policy averages one repeat opportunity per
group. That average conceals who could come back to whom.

## Reproduce the table

List the early slot first and the late slot second. Alternatively, run
this block with Python 3.11 or later. Each output row gives the visitor
order, host order, available pairs on day two and the last two counts above.

```python
from itertools import product

first = {"AX", "BY"}
for visitors, hosts in product(("AB", "BA"), ("XY", "YX")):
    second = [v + h for v, h in zip(visitors, hosts, strict=True)]
    repeats = len(first.intersection(second))
    distinct = len(first.union(second))
    print(visitors, hosts, *second, repeats, distinct)
```

## What would change the interpretation?

**A question can travel.** Give the visitor a copy of the unfinished
drawing to take away. The counts stay the same. A different host may now
be able to continue the drawing, or notice something both people missed.
A visitor may prefer to work alone. In a real setting, keeping and sharing
a record would have costs and would need to be optional.

**The first question could be a condition of entry.** Add a booking form
that requires a specific question. Try it with a named question, with a
request to look around and with a request for help getting started. Check
whether each request can reach the table. Repeat with a host willing to
help phrase the question before booking. A register of accepted bookings
alone cannot tell us which routes were available.

**A repeat visit can end differently.** The visitor might return to see
the same host, start a different conversation or leave after finding an
answer. A non-return could mean the first session was enough. If someone
never had a workable slot, record that separately. An unknown reason
remains unknown.

## From the timetable to a possible study

A narrow hypothesis is that, for people who want to resume a shared task,
meeting the same person reduces the time both spend reconstructing it.
A competing explanation is that access to the unfinished work accounts
for the difference. A fresh partner might also suggest a quicker route.

A later comparison could vary partner continuity and availability of a
copy separately, keeping time, task and optional guidance constant.
Before revealing the second pairing, distinguish wanting to resume, wanting
to do something else and having no stated preference. Keep changes of mind.
For those choosing to resume, examine time to the first agreed next step,
including cases where it never occurs, and each person's effort. If a
copy removes the difference between partners, that would weaken the case
for a distinct contribution from familiarity in this task. If the pairing
itself affects who resumes, comparing only those who return could mislead.
Report how many were offered each arrangement and who could take it up.

That comparison would already select for a purpose. To study how purposes
emerge, include the earlier invitation and the option to explore without
a plan. Asking for an intention can itself suggest one. A later account
of when a question arose is a separate observation.

Before collecting anything, specify the comparison, missing observations,
selection into each session, privacy safeguards and the cost of asking.
Report unchanged and reversed results alongside any gains. The timetable
alone establishes no effect on learning, motivation or well-being.
