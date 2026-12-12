# CommitNext

**Build together. Contribute meaningfully. Share in the value created.**

An open-source initiative exploring a new model of collaboration, contribution and shared ownership in the age of AI agents.

## Why CommitNext?

Open source has fundamentally changed how software is built. Git has given us a remarkable infrastructure for distributed collaboration, version control and collective development.

AI is now changing who can build software, how quickly they can build it and what resources they need to do so.

Yet several fundamental questions remain unanswered:

- How do independent contributors collectively build something that could become a sustainable business?
- How do we recognise contributions beyond code?
- How do humans and autonomous agents coordinate across successive stages of a project?
- How do we preserve the history of value creation when a project evolves into something commercially significant?

CommitNext is an attempt to address these questions through open infrastructure.

We envision an environment where developers, designers, researchers, domain experts and AI agents can participate in building projects without necessarily belonging to the same organisation, working at the same time or committing to the entire lifecycle of a project.

## The concept

CommitNext introduces a relay-based model of collaboration.

Rather than requiring a permanent team to build a project from beginning to end, projects are organised into smaller, defined stages called **legs**.

A contributor can take responsibility for a leg, work independently or alongside AI agents, document their contribution and hand the project over to the next contributor.

Each handoff becomes part of the project's history. Each contribution becomes part of its collective record.

The ambition is to make collaboration continuous without requiring the contributors themselves to be continuously available.

## Architecture

CommitNext is structured around three interconnected components.

### 01 — Browser Workspace

A private working environment where contributors can coordinate human and AI-assisted work.

The workspace is intended to support:

- Access to project repositories and contextual information.
- Integration with AI agents and external tools through protocols such as MCP.
- Human supervision and approval of agent-generated work.
- Documentation of decisions, resources and contributions.
- Preparation of structured handoffs.

Contributors should be free to bring their own tools, models and working methods.

CommitNext should provide coordination infrastructure rather than impose a particular development environment.

### 02 — Relay Library

A shared catalogue of projects and their available development legs.

Each leg can define:

- Its objective and expected deliverables.
- Required skills and resources.
- Dependencies on previous legs.
- Acceptance criteria.
- Contribution and handoff status.

Contributors can discover opportunities, propose new legs, claim existing ones and submit completed work for review.

A project can move through multiple parallel or successive legs without requiring a fixed team.

### 03 — Project Repositories

Git repositories remain the source of truth for project code and version-controlled outputs.

CommitNext is not intended to replace Git or GitHub.

Instead, it introduces a coordination and contribution layer around existing repository infrastructure, connecting code, decisions, resources, contributors and project milestones.

## How a relay works

1. A project is created and broken down into actionable legs.
2. A contributor claims or proposes a leg.
3. The contributor works independently or with AI agents.
4. Work and relevant contributions are documented.
5. A structured handoff is submitted for human review.
6. Approved work is integrated through the project's established governance process.
7. Subsequent contributors build on the previous work.

Rejected handoffs can be revised and resubmitted. Approval does not automatically imply a code merge or the allocation of ownership.

## Recognising contributions

Not all valuable contributions take the form of code.

CommitNext aims to recognise three broad categories of contribution:

| Contribution | Examples |
|---|---|
| Work | Development, design, research, testing, documentation, product development |
| Compute | AI inference, hosting, infrastructure and computing resources |
| Network | Introductions, partnerships, distribution, customer discovery and access to expertise |

The proposed contribution ledger would provide a transparent and auditable history of what participants have contributed to a project.

Contributions should be attributable, supported by appropriate evidence and subject to review and dispute resolution.

The ledger must recognise human participation even when significant parts of the work are performed by AI agents.

### Contribution records are not ownership rights

This distinction is fundamental.

A recorded contribution does not, by itself, constitute equity, intellectual property ownership, a financial entitlement or an enforceable claim against a project or company.

CommitNext intends to explore mechanisms through which verified contributions could inform future allocations of ownership or economic participation.

Any such allocation would require an appropriate legal framework, explicit agreements, project governance and compliance with applicable laws.

The contribution ledger is intended to establish evidence of participation, not to manufacture legal rights.

There is no guaranteed financial return for contributing to CommitNext or to projects using its infrastructure.

## What we want to build first

CommitNext is at its founding stage. The architecture described here is a proposal, not a description of a production-ready platform.

The first objective is to demonstrate a complete, functional collaboration relay before introducing unnecessary complexity.

### Initial development opportunities

| Area | Initial development objective |
|---|---|
| Project and leg model | Define a common schema for projects, legs, dependencies and deliverables. |
| Relay state machine | Implement claiming, submission, review, rejection, revision and approval workflows. |
| Git integration | Associate project legs with repositories, issues, commits and pull requests. |
| Browser workspace | Build a lightweight interface for managing work, project context and handoffs. |
| Contribution ledger | Develop an append-only contribution history with attribution, evidence and review status. |
| MCP integration | Explore how agents can retrieve project context and prepare structured handoffs. |
| Identity and permissions | Establish contributor identities, workspace isolation and role-based access. |
| Governance | Explore fair contribution assessment, dispute resolution and project-level decision-making. |

The initial implementation should favour simplicity, interoperability and testability.

We do not need a blockchain, token economy, proprietary AI model or decentralised computing network to demonstrate the core concept.

Those decisions should follow demonstrated needs rather than precede them.

## Design principles

**Human agency**

AI agents should extend human capabilities. Consequential decisions should remain attributable and subject to meaningful human oversight.

**Open infrastructure**

Projects should be portable. Contributors should not become dependent on a proprietary environment to access their own work.

**Transparent attribution**

The history of a contribution should remain visible as a project evolves.

**Privacy by design**

Private workspaces, credentials, personal information and unpublished work must remain protected.

**Interoperability**

CommitNext should work with existing development tools, repositories, AI models and protocols wherever possible.

**Fair participation**

The mechanisms for recognising contributions should be understandable, contestable and resistant to manipulation.

**Simplicity first**

Build the smallest functional system that validates the collaboration model before adding complexity.

## How to contribute

CommitNext is looking for founding contributors who want to help shape its technical architecture, governance and underlying philosophy.

You do not need to be a full-stack developer or an AI researcher to participate.

We welcome contributions from:

- Frontend and backend developers.
- AI agent and MCP developers.
- Distributed systems engineers.
- Security and identity specialists.
- Open-source maintainers.
- Product and UX designers.
- Researchers in collaborative governance and digital ownership.
- Anyone interested in exploring new models of collective value creation.

### Getting started

If you have access to this repository:

1. Familiarise yourself with the proposed architecture.
2. Review or open an issue addressing a specific development opportunity.
3. Propose an approach before undertaking substantial implementation work.
4. Submit your contribution through a pull request or documented proposal.
5. Include sufficient context for another contributor to continue your work.

Architecture proposals, constructive criticism and well-documented experiments are as valuable at this stage as working code.

The technical stack, contribution standards and governance model should emerge through informed discussion rather than premature commitments.

## Open questions

Some of the most important parts of CommitNext are deliberately unresolved.

- How should different types of contribution be assessed without reducing collaboration to a simplistic points system?
- How can we prevent fraudulent claims, duplicated contributions and artificial inflation of value?
- How should AI-generated work be attributed?
- What information should persist between successive contributors?
- How should abandoned legs be reassigned?
- How can projects transition from open collaboration to commercial activity while treating contributors fairly?
- What legal and governance structures could support meaningful shared ownership?

These are not peripheral challenges. They are part of what CommitNext exists to explore.

## Project status and licensing

CommitNext is currently an early-stage initiative under development.

The repository is private during its formative stage, with the intention of developing open-source infrastructure.

Licensing, intellectual property policies and contribution agreements will need to be established before broader public participation.

Until these frameworks are adopted, participation should not be interpreted as a promise of equity, compensation or future ownership.

## The longer-term vision

Git gave us a way to collaborate on code.

AI is giving us the ability to collaborate with intelligence beyond our own.

CommitNext asks what happens when we combine these capabilities with a meaningful infrastructure for recognising collective contributions.

Could an idea become a project, a project become a product, and a product become a company without losing sight of the people who made it possible?

We believe this is worth building.

**Every contribution should have a history. Every handoff should create a possibility.**

CommitNext.

[commitnext.com](https://commitnext.com)
