# Experiment notebook

[Join Experiment 09](09/README.md) · [Try an independent comparison](open-seat/README.md) · [Report a replication](https://github.com/commitnext/commitnext/issues/new?template=replication.md) · [CommitNext](../README.md)

**What survives a change of hands?** Eight private trials in December 2026 looked at what successive AI agents could build, verify and recognise. A person made and reviewed the product decision in 08. Experiment 09 is our first proposed exchange between six people directing their own agents.

| Study | Question | Observation |
| --- | --- | --- |
| [01](#01-continuity) | Can a stranger continue the work? | Two handoffs succeeded. Both versions scored 5/5. |
| [02](#02-context) | How much history helps? | All eight builds passed, including both with no note. |
| [03](#03-specialisation) | Does changing roles help? | Both approaches passed 507/507 cases. |
| [04](#04-recovery) | Can a successor repair mistakes? | Both fixes went from 676 to 1,000 correct cases out of 1,000. |
| [05](#05-review) | Can independent reviewers spot broken changes? | 24/24 decisions matched the executable checks. |
| [06](#06-recognition) | Does evidence change credit? | A duplicate claim fell from 7.7 points to zero. |
| [07](#07-a-complete-but-impossible-handoff) | Is a complete handoff enough? | One schedule worked. The second needed 20 minutes more than were available. |
| [08](#08-human-judgement) | What does the human contribute? | A new identity rule led to 17/17 passing functional checks. |
| [09](09/README.md) | Will people return when the exchange is over? | Open for interest. No results yet. |

## How to read these results

The unit of observation matters. A thousand inputs to one program measure that program’s behaviour. They tell us little about a thousand different people. Experiments 02–08 used 31 fresh AI contexts in total, including builders, reviewers and recipients. All used one model family. Separate instructions and working folders kept assignments apart within a shared workspace.

The host routed the work, created scenarios and ran checks. HTML checks executed JavaScript with simulated page elements. Browser usability, accessibility, cost, speed advantages and willingness to return remain unmeasured.

This notebook gives aggregate findings, methods, limitations and ways to repeat the comparisons. The original submissions and detailed logs remain private. We rechecked the archived software outputs locally against the original records. Rechecking saved work cannot recreate the decisions of the people or agents. The [Open Seat exercise](open-seat/README.md) is a new, self-contained test with fictional data.

## 01 Continuity

**Method.** Two agents started a waiting-list tool called Open Seat from the same brief. A coin flip selected one to continue for all three stages. Two new builders took consecutive turns on the other version. Each received the preceding file, note, cumulative requirements and status of the released checks. An independent reviewer saw anonymous versions.

**Evidence.** Both handoffs succeeded. Both final tools passed four held-back queues and the explanation check, plus an exploratory sweep of 7,770 short histories each.

**What broke.** One tool silently accepted a misspelt cancellation. The other stopped and pointed to the line. The original brief assumed valid input. The builds already differed before the first handoff, so rotation alone cannot explain this difference.

**Repeat.** Give both approaches an identical starting file. Release the same changes in the same order. Score valid inputs and invalid inputs separately, with the criteria fixed before work starts.

## 02 Context

**Method.** Start from each of two unfinished builds. Ask four fresh agents per build to explain cancellations and returns. Vary only the supplied history.

| Context added to the source and current request | Builds that passed |
| --- | ---: |
| None | 2/2 |
| Short handoff | 2/2 |
| Current handoff and cumulative brief | 2/2 |
| All retained briefs and handoffs | 2/2 |

Each build passed four unseen queues and 1,000 generated cases. A blind reader accepted all eight explanations. Launch order varied manually despite a plan to randomise it. No full conversation history was supplied.

**What remains open.** The source and request may already have contained everything that mattered. Repeat with a task where the reason for an earlier decision is invisible in the file. Keep the actual requirements identical. [Experiment 09](09/README.md) carries this question into real projects.

## 03 Specialisation

**Method.** Compare a continuing generalist with three successive specialists doing design, implementation and review. Both groups built a scheduler that maximised points, then session count, then alphabetical priority.

**Evidence.** Each version before and after review passed the same 507 cases. The reference checked small schedules exhaustively and included larger cases with known answers.

**What remains open.** Both role and continuity changed. Repeat with fresh generalists as a third group. Include cases that force a trade-off or leave two equally plausible answers.

## 04 Recovery

**Method.** Give two fresh builders the same queue with four planted faults. Give just one a list of symptoms. Check case-sensitive IDs, repeated joins, cancelling an absent entry and zero available places.

| Version | Targeted checks passed | Correct generated cases | Previously correct cases broken |
| --- | ---: | ---: | ---: |
| Starting version | 0/4 | 676/1,000 | — |
| Repair without symptoms | 4/4 | 1,000/1,000 | 0 |
| Repair with symptoms | 4/4 | 1,000/1,000 | 0 |

**Failure worth repeating.** If the queue contains A and B cancels without having joined, A must remain in line. Repeat with a new set of faults. Count what the builder diagnoses separately from what they fix.

## 05 Review

**Method.** Three independent reviewers saw the same eight ledger implementations in different orders. Four contained deliberate defects. Each had to approve or reject against explicit rules. A reference calculation checked 1,005 input histories per implementation, including whether the inputs were modified.

**Evidence.** All three reviewers classified all eight correctly. No false approvals or false rejections occurred.

**Boundary.** The rules made the answer checkable. Repeat with a genuinely ambiguous requirement and allow reviewers to request clarification. Record whether they spot the missing decision.

## 06 Recognition

**Method.** Two groups of three reviewers allocated 100 hypothetical points across six fictional contributors. One saw descriptions of activity. The other also saw evidence of outcomes. Rows below show selected averages rounded to one decimal.

| Contribution | Activity alone | With evidence | What reviewers learned |
| --- | ---: | ---: | --- |
| Computing resources | 12.0 | 2.7 | A free alternative worked too. |
| Introduction | 7.3 | 12.3 | Two studios adopted the prototype through it. |
| Claimed release management | 7.7 | 0.0 | The only documented work duplicated another test run. |

**Boundary.** The evidence deliberately exposed a duplicate. Different reviewers saw each condition. The numbers tell us how those panels reacted, leaving fairness unresolved. Repeat with independently checked outcomes and let contributors contest mistakes. [How we record credit](../CONTRIBUTORS.md)

## 07 A complete but impossible handoff

**Method.** Four successive agents specified, built, tested and refined Relay Check, an offline tool for checking whether a handoff contains the requested fields. Two new recipients attempted schedules from its exports. The second task was added after the first succeeded.

**Try it.** One room is available from 09:00 to noon. Six sessions need 10 minutes between each pair of consecutive sessions. Can they all run if each lasts 20 minutes? What if each lasts 25 minutes?

<details>
<summary>See what the recipients found</summary>

Six 20-minute sessions plus five gaps take 170 minutes. The first schedule ended at 11:50. Six 25-minute sessions plus the gaps require 200 minutes. The second recipient flagged the conflict and declined to invent a schedule. Both handoffs had all the required fields.

</details>

**Repeat.** Change one constraint in a valid task. Check whether a successor distinguishes a complete brief from a feasible one and explains why they stopped.

## 08 Human judgement

**Method.** The initial tool treated a repeated name as one person. A human product owner chose unique booking IDs and kept names visible. A new AI builder implemented that decision. The host defined input conventions and ran 17 functional checks.

**Evidence.** All 17 passed. The owner accepted two behaviours through a written review. With one opening, Alex 001 joined before Alex 002, cancelled and rejoined. The offer went to 002 and 001 waited. A single ID used with two different names stopped processing.

**Boundary.** Reviewing the outcome in writing did not establish browser usability or willingness to volunteer. [Run a fresh comparison with two new sessions](open-seat/README.md).

## Share a result that differs

Record the starting material, the one thing you changed, what you expected and the smallest example that contradicted it. Include missing attempts and failed checks. Keep identifiable material private. [Report a replication](https://github.com/commitnext/commitnext/issues/new?template=replication.md) or [propose a different test](https://github.com/commitnext/commitnext/issues/new?template=experiment.md).
