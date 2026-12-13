# What does assistance help people learn?

**Evidence note · 13 December 2026** · [Research programme](RESEARCH_PROGRAMME.md)
· [Requirements R00 and R04](../requirements/LEDGER.md)

Can a system give someone more time today and help them handle an unfamiliar
situation tomorrow? A useful design might do both. It might also take over a task
that the person is quite happy never to practise again. We need to ask which
capability the person values and under what conditions they need it.

Consider a synthetic example. Two people correctly anticipate every alert on a
familiar display. One recognises a pattern in the underlying signal. The other
recognises a cue specific to that display. If the cue changes, their first attempts
may differ. If both work out the new cue by the following week, measuring only
at the end of the week could hide a difficult transition. Measuring only on the
first day could miss how quickly someone learned to adapt.

## What the evidence supports

This targeted reading adds five papers to the programme's existing assessment of
co-adaptation. The source notes below distinguish observations from proposed uses.
The selection is exploratory and cannot establish novelty or prevalence.

### Ask what a routine achieved before the change

[Lawton et al. (2025), interview study](https://doi.org/10.1111/dme.70153).
The authors interviewed 22 people after six to twelve months using Control-IQ.
Some described difficulty relinquishing frequent adjustments that had become
habitual. The authors identified support needs around changing routines.
The interviews leave open how well those actions worked under the earlier
configuration. A useful follow-up would reconstruct the cue, the action and its
consequences on both sides of the change, including cases where the old routine
was already burdensome. Source checked against the abstract and passages from
the methods and findings.

### Include people for whom a switch goes well

[Beato-Víbora et al. (2025), multicentre analysis](https://doi.org/10.1016/j.diabres.2025.112070).
Among 96 people who switched automated insulin delivery (AID) systems, mean
time in range (70–180 mg/dL) rose from 70.53% before switching to 75.73% at
14 days and 75.65% at three months. Most reported greater satisfaction.
These are group observations among people who switched. They cannot tell us
which routines transferred, what work changed or what would have happened
without the switch. Include successful, uneventful and difficult transitions.
Source checked at [abstract level](https://pubmed.ncbi.nlm.nih.gov/40020785/).

### Separate preparedness from frequency of practice

[Russell, Cook and Macleod (2026), practice article](https://doi.org/10.1177/2633559X251346709).
The authors discuss potential skill loss and recommend preparation and training
for interruptions to AID. This gives a reason to assess preparedness. It supplies
no estimate of how often skills decline. Someone may rarely perform a task yet
remain able to do it. A missing sensor or safeguard can also make a task harder
even when the person's skills are intact. Source checked against the discussion
and recommendations.

### Measure performance both during and after assistance

[Wada (online 2018, issue 2019), driver assistance](https://doi.org/10.1007/s10111-018-0514-y)
discusses how to adjust task difficulty to support skill development while
reducing workload. In the reverse-parking example, trajectory error improved
under some assistance settings and improvements were observed after assistance.
Steering torque measures physical effort. It cannot establish how much attention
a person has available for other activities. Source checked against the abstract,
parking results and discussion.

[Fitzsimons et al. (2020), robotic training](https://doi.org/10.1177/0278364920933654)
report two experiments with 68 participants in total. Their shared controller
selectively accepted or rejected inputs during practice. Participants showed
better learning and short-term retention than with unassisted practice. The useful
precedent is the comparison with equal practice time and a later performance test.
Long-term transfer to new systems and effects in diabetes remain open questions.
Source checked against the abstract and experimental conclusions.

### Revisit the existing co-adaptation result

[Kovatchev et al. (2025)](https://doi.org/10.1038/s41746-025-01679-y) combined
individualised replay with optimisation of AID settings. In the group that used
this combination first, improved time in range persisted over the following six
weeks after the added intervention ended. AID continued. The result leaves the
contributions of learning, settings and their interaction unresolved. Source
checked against the reported group trajectories and discussion. See the
[earlier assessment](https://github.com/Novum-Graphia-Research/project-live/blob/07f215ca9fcdf2f4d0204f6572deed84cb95df29/docs/research/COADAPTATION_TRIAL_PRIOR_ART.md).

## How to distinguish the explanations

The following is a measurement proposal. No participant study has been run.
It extends the exploratory work on [technology-mediated learning](https://github.com/Novum-Graphia-Research/project-live/blob/07f215ca9fcdf2f4d0204f6572deed84cb95df29/docs/research/TECHNOLOGY_MEDIATED_LEARNING.md)
and [transfer and reconstruction](https://github.com/Novum-Graphia-Research/project-live/blob/c40e261f20b3c3ddf179aa0cea28639bd8dc4387/docs/research/RELATIONAL_CAPABILITY/02_MEASUREMENT_AND_STRUCTURAL_TRANSFER.md).

**During ordinary use**, compare two offline ways to explain an alert on
synthetic traces. One shows a short explanation. The other lets someone explore
how the alert would change if a cue changed. Keep the underlying rule fixed,
match practice time and use an ordinary display as a baseline. Measure prediction
accuracy, uncertainty, time spent and reported effort separately.

**On the first unfamiliar case**, change the display while preserving the rule.
In a separate case, preserve the display and change the rule. Ask what the
system will do and what evidence would change that prediction. Counterbalance
task order and include an unchanged repeat to estimate practice effects.

**After further practice**, track how quickly a workable strategy emerges,
the effort it takes and which predictions hold up on delayed, unseen examples.
Better familiar performance alone supports a narrower claim than transferable
learning. Faster recovery can matter even if the first attempt is poor. If the
simpler explanation works equally well with less effort, prefer it for that task.

For independently planned real-world transitions, gather a baseline and compare
with people whose configuration remains stable. Record simultaneous changes in
training, settings, features and circumstances. A switch offers an observation
point, with selection and confounding to address. Keep treatment and protective
functions independent of the study. All experimental changes above are offline.

### Candidate interview prompt

> Think of something you used to do regularly with your previous system.
> What, if anything, changed about it when you switched?

Ask what prompted the routine and how useful it was before the change. Did it
still work immediately, become useful again later, need replacing or cease to
matter? What became easier or harder to do in everyday life? Allow uncertainty
and no change. Pilot the wording before use. A recollection can suggest what to
test, while a matched task can check a specific prediction. Neither alone
establishes how a capability developed.
