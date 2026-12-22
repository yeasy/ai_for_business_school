## Chapter Summary

**As models become widely available, what belongs to a company is the knowledge it supplies, the systems it connects, and the limits it sets on what agents can do.**

- **Chain of thought and reasoning models (5.1).** Reasoning before answering improves accuracy on complex tasks but uses more tokens. Match reasoning depth to the value of the task, and do not treat written reasoning as an audit trail.
- **Tool calling (5.2).** The model only requests an action, and a runtime outside the model executes it, so the runtime is where permissions are enforced. What an agent can accomplish often depends on the readiness of the company’s interfaces. Use graphical interaction only for systems without an API.
- **RAG (5.3).** The system retrieves evidence before answering. Success depends more on the knowledge base than on the model. A company can rent a model, but it must build its own knowledge base.
- **Memory and context engineering (5.4).** Context is a scarce resource. Providing the right context often helps more than switching to a stronger model. Long-term memory needs rules for writing, correction, and deletion.
- **MCP and A2A (5.5).** MCP connects agents to tools and data and is the de facto standard. A2A connects agents to one another. Its specification has reached version 1.0, but cross-company use is still in its early stages. Make support for open protocols a selection criterion. Agents have completed real payments, but only as isolated demonstrations. Settle identity, spending limits, approvals, and reversals before authorizing an agent to transact.
- **Security boundaries (5.6).** As of mid-2026, prompt injection has no definitive solution. Limit the damage with four layers of defense: injection detection, least privilege, sandboxing, and human approval. Where all three conditions of the lethal trifecta apply, split the permissions or require closer review.
