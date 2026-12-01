# Shared State Management Design

## Purpose of Shared State

The storytelling application need a shared story state so that all three agents can access consistent information about the current narrative

The shared state contains the storys plot, the characters, the dialogue and the version information

The orchestrator retrieves the latest story state before coordinating agent contributions

approved story updates are kept in the shared database so that other agents and newly joined users can access the latest committed version

## Shared Story Data Structure

The shared story state will be represented using JSON.

Each story will have a unique identifier, version number, title, plot, character information, dialogue and status

the version number helps the system identify whether an agent is attempting to update an outdated story state

### Example Story State

```json

{
    "story_id": 1,
    "version": 1,
  "title": "The Secret Laboratory",
  "plot": "Sarah discovers a hidden laboratory.",
  "characters": [
    {
      "name": "Sarah",
      "personality": "Curious but cautious"
    }
  ],
  "dialogue": [],
  "status": "in_progress"
}
```

## Retrieving and Updating Shared State

The orchestrator retrives the latest story state from the PostgreSQL before coordinating the agents

Each agent recieves the relevant story information and produces a proposed contribution

Agents do not directly overwrite the shared database

The orchestrator collects and reviews the contributions before submitting approved updates to the database

When an update is committed, the story version number is increased

Subsequent requests retrive the latest committed story state, allowing agents and newly joined users to access the updated narrative

## Consistency and Conflict Resolution

The system will use optimistic concurrency control to manage any conflicting story updates

Each story has a version number which is checked before an update is committed to PostgreSQL

When an agent proposes an update, the orchestrator checks whether the version used by the agent matches the latest stored version

If the versions match then the update can be committed and the version number increases

If the versions dont match then the update gets rejected because the agent must retrieve the latest story state before proposing any revised contributions