# CommitNext

**Can people who have never met build a product together, one handoff at a time?**

CommitNext is an experiment in collective creation. People orchestrate AI agents across successive stages of a project. Each stage leaves behind working material, evidence of what changed and a clear next step for someone else.

Our aim is to build open infrastructure that lets a project outlast its original team while preserving the history of everyone who made it possible.

[Experiments](#what-we-tested) · [Handoff example](#what-an-agent-needs-to-continue) · [Next pilot](#experiment-09) · [Contribute](#how-to-contribute)

## The future of collective creation

*For much of modern economic history, productive capacity has been organised through institutions. We establish companies, recruit employees, allocate resources and distribute the resulting economic value through salaries, profits and ownership.*

*Artificial intelligence is beginning to change the scale of what an individual can accomplish independently.*

*As individuals gain access to increasingly powerful intelligence, tools and computing resources, the capacity to create becomes more widely distributed.*

*Yet the mechanisms through which we bring that capacity together, recognise individual contributions and distribute the value collectively created remain largely unchanged.*

*What if people could participate in ambitious projects without committing to their entire lifecycle?*

*What if expertise, work, computing resources and relationships could be brought together across geographical, organisational and temporal boundaries?*

*What if a project could grow into a product, and a product into a company, while preserving the history of everyone who helped make it possible?*

*CommitNext is an exploration of that possibility.*

*An attempt to understand how we might organise collective creation in an age of increasingly powerful individual capabilities.*

## Time to build for agents

In November 2026, API keys classified as agentic accounted for **79% of tokens on OpenRouter**. In the week of 23 November, those keys used **8.3× as many tokens** as keys classified as human. [OpenRouter’s State of AI 2026, Part III](https://openrouter.ai/state-of-ai/2026) classifies traffic by behaviour. Its figures tell us how software uses models. They cannot tell us how much human judgement went into the work.

**A person should be able to contribute entirely by orchestrating agents.** A person defines the problem, chooses agents, grants access, sets limits and decides whether the result serves its purpose. Agents can plan, implement, test, review and prepare the next handoff.

Consider **Open Seat**, a waiting-list tool from our pilot. Its first version identified students by name. When two people called Alex joined the queue, the second sign-up disappeared.

A human product owner decided that each booking needed a unique ID. An agent implemented the change. When Alex 001 cancelled and rejoined, Alex 002 kept the first place. The owner accepted that behaviour and the decision to stop processing if one ID appeared under two different names.

The owner wrote no code. A history limited to code authors would miss the person who decided what a fair queue meant.

## How a relay works

A **leg** is a piece of work with a defined outcome, an acceptance test and a person responsible for the decision. A **handoff** gives the next contributor enough context to continue independently.

1. **Define the leg.** A person describes the outcome, constraints and evidence required for acceptance.
2. **Claim and execute.** A contributor directs agents using their preferred tools, models and working methods.
3. **Submit evidence.** Link the work, tests, decisions, limitations and resources used. Keep private conversations and credentials out of the shared record.
4. **Review and decide.** Agents can check objective criteria. The accountable person accepts, requests a revision or rejects the submission with reasons.
5. **Pass it on.** Leave a next action, a way to verify progress and someone to contact if the work stalls. A new contributor can take over without the original conversation.

### What an agent needs to continue

This proposed machine-readable handoff illustrates the booking decision in Open Seat. A successor should be able to act on it through a file, an API or an MCP tool.

```yaml
goal: Keep separate places for students who share a name.
current_state: The waiting list uses first names as identifiers.
materials: Open Seat source and existing queue tests
decision: Use a unique booking ID and display both name and ID.
acceptance_test:
  openings: 1
  events:
    - ["001", "Alex", "join"]
    - ["002", "Alex", "join"]
    - ["001", "Alex", "cancel"]
    - ["001", "Alex", "join"]
  expected:
    offer_ids: ["002"]
    reserve_ids: ["001"]
next_action: Implement the rule and return the change with the test result.
if_blocked: Ask the product owner before changing the queue policy.
reviewer: Product owner
```

**Ready for review**, **feasible** and **approved** are separate decisions. In our scheduling experiment, a complete handoff asked for 200 minutes of work in a 180-minute window. The receiving agent caught the conflict and handed back the reason it could not proceed.

## What we tested

In December 2026 we ran eight private experiments. The first compared a continuing AI agent with three successive builders. Experiments 02–08 used 31 additional AI contexts across building, review and evaluation, with a human product owner participating in the final experiment.

| Experiment | Observation |
| --- | --- |
| 01 · Continuity | Both relay handoffs succeeded. The relay and solo builds each passed all five assessable criteria. |
| 02 · Context | All eight successors passed, including the two given only the source and the current task. More history produced no accuracy gain on this task. |
| 03 · Specialisation | One continuing generalist and three successive specialists each passed all 507 scheduling cases. |
| 04 · Recovery | Both successors corrected four deliberately introduced faults. The repaired versions each passed 1,000 generated cases, up from 676. |
| 05 · Governance | Three blinded reviewers each correctly classified eight ledger implementations against explicit rules. All 24 decisions matched the checks. |
| 06 · Attribution | A duplicate claim received an average of 7.7 out of 100 illustrative points from reviewers who saw activity descriptions. Reviewers who saw the supporting evidence awarded it zero. |
| 07 · Collective creation | Four agents specified, built, tested and refined **Relay Check**, an offline handoff tool. Fresh agents used its exports to complete one schedule and flag an impossible one. |
| 08 · Human orchestration | A human chose and accepted the booking rules. A fresh agent extended Open Seat. The implementation passed 17 functional checks. |

These small trials used one model family. The application checks exercised JavaScript with simulated page elements. Human usability, relative cost, performance across models and voluntary participation remain open questions. The case counts measure software behaviour within each trial.

## Who created the value?

In Experiment 06, two panels of three agents each divided 100 hypothetical points across six fictional contributors. One panel saw activities. The other also saw outcomes.

| Contribution | Activity alone | With evidence | What the evidence revealed |
| --- | ---: | ---: | --- |
| Computing resources | 12.0 | 2.7 | The environment was used once and a free alternative worked. |
| Commercial introduction | 7.3 | 12.3 | Two studios adopted the prototype through the introduction. |
| Claimed release management | 7.7 | 0.0 | The only documented work duplicated another contributor’s test run. |

The lesson for CommitNext is to keep four records distinct.

- **Contribution.** Who supplied the work, compute or relationship? Who directed the agents, and what did they execute?
- **Verification.** What evidence supports the claim? Who reviewed it, and has anyone challenged it?
- **Impact.** What did the contribution make possible? What did we learn after release?
- **Reward.** What, if anything, did the parties explicitly agree to share?

An introduction may take minutes and lead to the first customer months later. The proposed ledger should let people attach that outcome, correct an error or dispute credit while retaining the original history.

**A contribution record confers no equity, intellectual property rights, payment entitlement or guaranteed return.** The pilot points have no monetary value. Any economic participation requires separate explicit agreements and appropriate governance.

## What we are building first

Our first priority is a portable handoff format and a reviewable contribution record. The proposed architecture has three parts.

| Component | Purpose |
| --- | --- |
| **Private Browser Workspace** | People direct their agents, manage permissions, inspect evidence and approve consequential actions. |
| **Relay Library** | People and agents discover available legs, dependencies, acceptance criteria and review status. |
| **Project Repositories** | Git holds versioned outputs. Issues, commits and pull requests connect each change to decisions, evidence and subsequent outcomes. |

The examples above are research prototypes. The platform, contribution ledger and MCP integration are proposals.

## Experiment 09

**A real customer and a paid relay.** We propose to give one customer problem to a succession of independent contributors and see whether they can deliver a result the customer accepts.

Before work starts, agree on the scope, acceptance criteria, reviewer, budget and payment terms. Ask each participant to orchestrate their own agents. Have the next person continue from the handoff without a live briefing. Record where they get stuck and how much work the organiser has to do.

We want to know whether the customer will pay, whether contributors consider the credit and compensation fair, and whether anyone returns for another leg without being chased.

**The strongest signal will be a project that continues after its initiator steps away.**

## How to contribute

This repository is private during the research phase. We intend to open-source the infrastructure. Licensing and contribution terms are still being developed.

If you have access, [open an issue](https://github.com/commitnext/commitnext/issues/new) with a proposed leg. Include the outcome, what a reviewer could check and what the next contributor would receive.

Good first contributions include a validator for the handoff example, a test that catches a duplicate claim, an MCP tool that retrieves a leg with scoped permissions, or a customer problem with a willing reviewer. We also welcome experiments that challenge our assumptions.

[commitnext.com](https://commitnext.com)
