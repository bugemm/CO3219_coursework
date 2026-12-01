# Technology Choices and Justification

## PostgreSQL

### Purpose

Im using PostgreSQL as the shared database for the multi agent storytelling system. it will store story, the characters, dialogue and version information.

The orchestrator retrieves the story information from PostgreSQL befoe coordinating contributions from the agents. if changes are approved, it is also then saved to the database.

### Why PostgreSQL?

PostgreSQL supports database transactions which is useful because we have multiple agents or users that might attempt to update the same story.

The system uses a version number to identify outdated changes. before anything is saved, PostgreSQL checks whether the expected version matches the stored version.

If the version matches then the update is saved and version number increases. otherwise, the update gets rejected.

PostgreSQL also supports JSONB, this lets information like the character details and dialogue be stored alongside other story information

### Limitations

A single PostegreSQL server could be a problem because having simultaneous updates could lead to version conflicts. this needs to be considered when designing fault tolerance and scalability.

## Python

### Purpose

Python is used to create the three storytelling agents and the orchestrator that will coordinate them

### Why Python?

Ive decided to use Python because its simple and libraries that support aI and database connections. it also works well with PostgreSQL which is being used to store the story data. Compared to Java, python is easier to wrtie and test so its a good choice for this project

### Limitations

Python can be slower than other programming languages, primarily when handling tasks that need a lot of processing power but this might not be a huge problem for our system because theres a lot of communication between the database and an AI model.

## Custom Orchestrator

### Purpose

The orchestrator manages how the three agents work together. it gets the current story from the PostgreSQL and passes information between the agents and saves approved changes.

### Why Custom Orchestrator?

We're using a custom orchestrator because our system only has three agents, all of which havespeciifc responsibilities. this gives us more control over how the agents communicate and how story updates are handled without needing anything complex.

### Limitations

As the system grows, having more and more agents handling failiures could become difficult. something like LangGraph could help prevent this but our custom approach seems suitable for the current design.

## Gemini API

### Purpose

Gemini API will allow the three storytelling agents to create story content like plot events, character actions and dialogue.

### Why Gemini API?

We've landed on Gemini because it can generate text based on given instructions or existing story information. this is useful because in our system each agent has a different role in creating the same story. Having an API means we dont need to run a large AI model within our VMs too.

### Limitations

Gemini relies on an external service so the system demands an internet connection for it to function. this could have effects on response times and nowadays there are usage limits, all of which affect performance.

## FastAPI

### Purpose

FastAPI is what'll let the orchestrator and storytelling agents to communicate while running in separate containers.

### Why FastAPI?

fastAPI works with python and creates APIs to for communication between services. each agent can recieve requests from the orchestrator and return its results. this is useful for our system as the agenets need to work together but also run independantly.

### Limitations

communication between containers relies on the network so having connections problems or unavailable agents could delay story generation. these are things we'll have to handle when actually implementing the system

## Consistency and Fault Tolerance

### Shared State Consistency

Our system uses PostgreSQL to  store a shared version of the story. each story has its own version nuymber which raises everytime a new update is approved and saved.

speaking of which, before an update is savedm the orchestrator checks whether the verson used by the agent proposing an update matches the version thats stored in the database. if the versions match then the update is successfully saved. otherwise it just gets rejected because the version is outdated.

This is good because it means the agents have to work with the latest story information before they can make changes; reducing the risk of one agent overwriting the other agents contributions

Our system will use strong consistency for approved story updates. this means the agents have to use the latest saved version of the story before their proposed changes can be accepted and saved. this is important because working with outdate dinformation can lead to version conflicts and an inconsistent story

### Fault Tolerance

The system is designed to handle situations where an agent might fail or stop responding. if this were to happen, the orchestrator is responsible for retrying the request or completely halting the current story update without saving incomplete changes.

PostgreSQL stores the latest approved version of the story. this lets the system to basically pick up from the last officially saved state of the story once the failed service becomes available again.

Unfortunately, if the database itself becomes unavailable then the story updates would be forced to wait until the connection is restored

### CAP Theorem

This explains the tradeoff between consistency, availability and partition tolerance in distributed systems.

Our system is made to prioritise consistency in events of network failure because all the agents need to work with the latest approved story. if the database goes down, the system should temporarily stop accepting new story changes rather than risk further conflicts between the agents proposed updates.

this shows how the system prioritises consistency over availability in events of communication failures between components.