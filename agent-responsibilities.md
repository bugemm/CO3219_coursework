# Multi Agent Storytelling System

## Agent Responsibilities

### Agent 1: Plot Agent
**Responsibilities:**
The plot agent creates the storyline by proposing new events and progressing the plot while also considering what has already happened in the story

**Input:**
-The Users original story promt
-The current story and its previous events
-Existing characters and story constraints

**Output:**
-Proposed plot events
-Suggestions for how the story should progress
-Updated Plot information for other agents to review

### Agent 2: Character Agent
**Responsilities:**
The character agent creats characters, their personalities, motivations and relationships. it makes sure each character is developed consistently throughout the story

**Input:**
-The current story and its existing characters
-Proposed events from the plot agent
-Previous character information and relationships

**Outputs:**
-New character descriptions
-Proposed changes to existing characters
-Feedback on whether plot events match established characters

### Agent 3: Dialogue and Review Agent
**Responsiblities:**
Theis agent generates conversations between the characters and evaluates the story for inconsistencies. it reviews the contributions from other agents and suggests any potential narrative improvements

**Input:**
-The current story and its previous events
-plot proposals from the plot agents
-Character information from the character agent
-Existing dialogue and story constraints

**Outputs:**
-Proposed dialogue between characters
-Feedback on plot and character consistency
-Suggested revisions to improve narrative coherence