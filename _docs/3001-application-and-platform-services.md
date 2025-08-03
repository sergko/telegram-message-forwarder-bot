# ADR 3001: Application and Platform Services

## Status

Proposed

## Context

The project requires a set of new features, including message summarization, content aggregation, and structured data management. These features will be implemented as a set of application and platform services.

## Decision

We will implement the following services:

*   **Source Service:** This service will be responsible for fetching messages from a list of Telegram channels.
*   **Destination Service:** This service will be responsible for sending messages to a private Telegram channel or group.
*   **Data Processing Service:** This service will be responsible for filtering, summarizing, and transforming messages.
*   **Logging Service:** This service will be responsible for logging all messages that are not marked as favorites or interesting.

## Consequences

This service-oriented architecture will allow for a more modular and extensible design. Each service can be developed and tested independently, which will facilitate development and maintenance.
