# How a relay works

A **leg** is a piece of work with a defined outcome, an acceptance test and a person responsible for the decision. A **handoff** gives the next contributor enough context to continue independently.

1. **Define the leg.** A person describes the outcome, constraints and evidence required for acceptance.
2. **Claim and execute.** A contributor directs agents using their preferred tools, models and working methods.
3. **Submit evidence.** Link the work, tests, decisions, limitations and resources used. Keep private conversations and credentials out of the shared record.
4. **Review and decide.** Agents can check objective criteria. The accountable person accepts, requests a revision or rejects the submission with reasons.
5. **Pass it on.** Leave a next action, a way to verify progress and someone to contact if the work stalls. A new contributor can take over without the original conversation.

## What an agent needs to continue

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

[Try a new version of this exercise](../experiments/open-seat/README.md) · [Review the scheduling failure](../experiments/README.md#07-a-complete-but-impossible-handoff)

## What a future platform could support

For now a file, an agreed test and a written handoff are enough to run a relay. These three ideas are proposals to explore if the experiments reveal a need for them.

| Component | Purpose |
| --- | --- |
| **Private Browser Workspace** | People direct their agents, manage permissions, inspect evidence and approve consequential actions. |
| **Relay Library** | People and agents discover available legs, dependencies, acceptance criteria and review status. |
| **Project Repositories** | Git holds versioned outputs. Issues, commits and pull requests connect each change to decisions, evidence and subsequent outcomes. |

The platform, contribution ledger and MCP integration remain proposals.

[Back to CommitNext](../README.md)
