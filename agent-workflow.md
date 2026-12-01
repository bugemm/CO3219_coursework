# Multi Agent Storytelling System

## Agent Collaboration Workflow

### Orchestrator

The Orchestartor coordinates the three storytelling agents.

It recieves user requests, retrieves the current story state and manages the order in which agents contribute

The orchestrator also manages feedback between the agents, reuests revisions when inconsistencies are identified and coordinates approved updates to the shared story

### Step 1: User request and Plot Generation

The user submits a story prompt or requests a continuation of an already existing story

The orchestrator recieves the request and retrieves the latest story state from shared storgae. for a new story, it makes an intiial story state

The orchestrator sends the promopt, current plot, existing characters and relevenat story contraints to the plot agent

The plot ahent analyses this information and proposes new plot events

The proposed events are returned to the orchestrator for coordination and review. the plot agent doesnt directly overwrite the shared story

### Step 2: Character Development and Feedback

The orchestrator sends the plot agents proposed events and the current story state to the character agent

The character agent analyses the proposed events and checks whether or not they are consistent with the existing characters, personalities and relationships

It may propose new characters, develop existing characters or suggest changes to the plot

The Character Agent returns its contributions and feedback to the orchestrator

If inconsistencies are found, the orchestrator can request revisions from the Plot Agent before the story is updated

### Step 3: Dialogue Generation and Story Review

The orchestrator sends the proposed plot events, character information and current story state to the dialogue and review agent

The Dialogue and Review agent creates conversations that reflect the characters personalities and the events taking place in the story

It also evaluates the proposed contributions from the other agents to find contradictions, inconsistencies or missing information

The agent returns its proposed dialogue, feedback and suggested revisions to the orchestrator

If problems are found, the orchestrator can request revisions from the relevant agents before the story is approved and saved

### Step 4: Feedback, Revisions and Story Approval

The orchestrator collects contributions and feedback from the three storytelling agents

If an agent finds any inconsistency, the orchestrator sends the relevant feedback to the agent responsible for the proposed contribution

The agent revises its contribution and returns the updated proposal for another review

The orchestrator limits the number of revision attempts to avoid an endless feedback cycle

Once the proposed contributions pass the review, the orchestrator approves the story update