# Who gets the time back?

**Project LIVE · Skydive discourse study · proposed protocol v1.0 · 15 December 2026**

How does public discussion change as people move from watching a demonstration
to attempting a task, repeating it, modifying their routine or deciding to stop?
When someone reports that execution got faster, what happened to the time?

This exploratory companion to the [research programme](RESEARCH_PROGRAMME.md)
supports [R00 and R04](../requirements/LEDGER.md). It studies changes in the
composition of published accounts. Only explicit histories within an account
support a claim about a person's trajectory. Readers who never post are missing.

## Scope and distinctions

[OpenAI's launch description](https://openai.com/index/meet-skydive/) describes
an interface that can begin a task while a person is still giving instructions.
Use **executive automation** narrowly here for carrying out operations toward a
goal. Executive function in cognition also includes planning, inhibition and
switching. Code those separately when described.

**Intuitive automation** is a working contrast for support that helps someone
notice, interpret or anticipate changing conditions and decide whether to act.
Distinguish what the system infers, what it presents, what the person comes to
recognise, and who acts. Either role can occur in one episode. For example,
showing how a setting affects a pattern and applying a setting are distinct.

Record separately the interval over which observations acquire meaning, the
time available to intervene, the delay until a consequence is visible and the
time needed for recovery. Include immediate, cumulative and delayed consequences.
An operation that takes a second can produce obligations lasting weeks. A long
observation window can support a decision to leave things alone. No equivalence
of risks, competence, temporal scales or outcomes across domains is implied.
This design cannot establish clinical or cognitive effects.

## Sampling plan

- Pilot on 14–15 December 2026 to test coding only. Exclude from trend estimates.
  Use 52 non-overlapping Wednesday–Tuesday windows from 16 December 2026 through
  14 December 2027, indexed by publication date. Review the following Thursday
  in Europe/Stockholm. Preserve displayed dates if the source timezone is
  unknown. Exclude ambiguous dates from estimates and report them separately.
- A. Public discussion. Search the public web with each of
  `site:news.ycombinator.com/item "Skydive" "OpenAI"` and
  `site:forums.macrumors.com "Skydive" "ChatGPT"` plus the date window.
  Check the launch threads [HN](https://news.ycombinator.com/item?id=50895017)
  and [MacRumors](https://forums.macrumors.com/threads/openai-launches-skydive-for-real-time-mac-control-in-chatgpt.2496595/)
  for new replies separately. For each host take the first three distinct
  relevant threads in search order with dated replies, including the launch
  thread first if eligible. Read the first ten eligible replies in returned
  order per thread, including jokes and criticism. Maximum 60. Drop the
  opening item, repeats, quoted copies, removed, undated and unrelated text.
  Count one reply once, even when it mentions many tasks. Use evident Skydive
  discussion context to retain comparisons to other tools.
- B. Independent accounts. Search
  `"Skydive" "ChatGPT" ("tried" OR "tested" OR "using") -site:reddit.com -site:openai.com`
  with the same window. Read up to ten distinct dated public original articles,
  blog posts or creator test descriptions, in search order, one per work.
  Include unsuccessful attempts and non-use. Mark demos, promotional interest
  and descriptions without observed footage. Exclude reposts and derivatives
  of the same experiment. This deliberately use-oriented search is never pooled
  with A. Check official product and access changes as context only.
- Screen the first ten results per query where available. Record query, rank,
  source URL, publication date, retrieval cutoff, exclusions, missing pages,
  returned ordering and visible coverage. Respect access limits. Index visibility,
  ranking, nested replies, language, release events and changing forum mix all
  affect the sample. Empty retrieval is missing information, never evidence of
  zero use. Log late discoveries as dated supplements without altering old waves.
- C. Reddit extension pending appropriate permission. Use only a separately
  authorised source and methods. See the [research policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy)
  and [programme](https://support.reddithelp.com/hc/en-us/articles/49381918834964-Reddit-for-Researchers-Program).
  Proposed target communities are ChatGPT, OpenAI, apple, singularity and
  OpenaiCodex. Separate launch-thread follow-up from new threads matching
  Skydive with ChatGPT or OpenAI. Freeze permitted sampling, retention and
  deletion checks before collection. Earlier exploratory reading is excluded.

## Codebook

Assign one stage per entry using the most specific explicit evidence about
Skydive. Retain both a broad personal-use flag and a narrower routine-use flag.

| Stage | Decision rule |
| --- | --- |
| N | Speculation, questions, humour, an observed demo, other tools or unclear evidence |
| T | Explicit own attempt, including setup failure, without evidence of sustained use |
| R | Explicit use on multiple occasions or an established routine |
| S | Explicitly stopped or reverted after trying, even if it was once routine |

Personal-use accounts are T + R + S. Record prior repetition separately when
S follows R. Several tasks in one session remain T. A workaround is a separate
flag, not proof of repetition. Saying one would never try it is N. Record
self-reported duration separately from weeks since launch. Mark contested
readings and retain the alternative. Never infer usage from confidence.

For each personal account, record a brief non-identifying observation before
coding an interpretation. Preserve the following dimensions when supported.

| Dimension | Values or question |
| --- | --- |
| Role | Execution, interpretation, both, unclear. Who selects the goal and judges completion? |
| Time | Did the account describe a shorter action, verified end-to-end completion, or time actually used for something else? |
| Where time went | Discretionary time, more output, checking or repair, work shifted to another person, shorter expected turnaround, unchanged, unknown. Multiple allowed. |
| Capability | New access, ordinary success, unsuccessful attempt, mixed or unclear. What remains possible without help? |
| Adaptation | Person changes routine, person configures tool, tool responds now, persistent learned adjustment claimed, reciprocal change described, none stated. |
| Consequence | Who is affected, stakes, reversibility, time to notice, opportunity to interrupt and recovery burden. Preserve unknowns. |

A faster cursor alone gives no time-use outcome. Distinguish a reported
time saving from a named activity made possible. A changed setting does not
demonstrate learning. Capture pauses that aid thought as well as delays
people wish to remove. Distinguish a user's dissatisfaction from an error.

## Comparison and review

Primary series for A is (T + R + S) / all eligible replies, by host. Report
raw counts first. Secondary series are R / personal and S / personal, and
the share of personal reports that say where saved time went. Keep unknowns
visible. Show B separately. Denominator zero means unavailable. Always show
thread counts and the largest thread's share. Repeat with equal thread weights,
without the largest thread and separately for launch and new threads. With
one thread the leave-one-out result is unavailable.

Compare successive non-overlapping four-week blocks by summing counts. Use
weeks 1–4 as the prospective reference. Show matched-host changes and the
effect of dropping ambiguous classifications. Flag denominators below ten,
missing weeks and disagreements in direction. Avoid population estimates.
Review at weeks 2, 13, 26 and 52. Record methods version, analyst, retrieval
date and any missing history. At reviews, blindly recode every fifth retained
entry within each stratum in source order where permitted. Report disagreement
and whether a second human coder was available. A repeat by the same model
is a consistency check only. Preserve original and revised interpretations
separately under the [methodology](../METHODOLOGY.md).

Consider competing explanations. An increase in reports of checking may
reflect more people trying the tool. Compare within personal-use accounts.
A fall in complaints could reflect abandonment or a fix. Check versions,
explicit exits and continued uneventful use. If the trend disappears when
one thread is omitted, label it thread-sensitive. Silence cannot show that
a problem was solved or a skill lost.

## Time beyond the single task

A synthetic example illustrates the distinction. An organiser spends two
fewer minutes preparing a request. If six recipients each spend twenty extra
seconds interpreting it, the apparent saving has moved between people.
If their agents resolve the request without interruption, everyone might gain.
If more requests follow, the expected response interval might contract.
Track explicit accounts of all three possibilities and of unchanged routines.
Record machine latency, human attention, elapsed time and social expectations
in separate fields. Do not extrapolate aggregate hours from anecdotes.

## Evidence boundary

This is a methods proposal. Public text contains no individual observations.
Use permitted public sources only. Keep working notes private and minimal,
without handles, identifiable stories, raw transcripts or cross-site identity
matching. Check deletion and retention requirements before reuse. No contact,
participant tracking, device access, clinical intervention or software change.
A consented follow-up of the same people would require separate design and
review. No independent review or validation is claimed. Drafted with AI assistance.
