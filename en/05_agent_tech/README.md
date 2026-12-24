# Chapter 5 The Core Technologies Behind Agents

Chapter 2 described an agent as a “digital employee who can deliver results” and examined where it can be useful. This chapter asks **how agents work and where they can fail**. Managers need to understand both to assess a vendor’s claims, estimate costs, decide which actions to authorize, and set criteria for accepting the results.

The six sections cover reasoning, action, retrieval, memory, connectivity, and security.

- [5.1 Chain of Thought and Reasoning Models](5.1_cot.md) examines when extra computation improves an answer enough to justify its cost.
- [5.2 How AI Takes Action: Tool Calling](5.2_tool_use.md) explains how a model can operate software and interact with an operating system.
- [5.3 Retrieval-Augmented Generation](5.3_rag.md) covers how a company supplies its private knowledge to a model.
- [5.4 Memory and Context Engineering](5.4_context_eng.md) explains why providing the right context often helps more than switching to a more capable model.
- [5.5 MCP and A2A](5.5_mcp_a2a.md) examines how two open protocols simplify integration and what that means for businesses.
- [5.6 Prompt Injection and Unauthorized Actions](5.6_security.md) identifies new security risks and four layers of technical protection.

[Section 5.2](5.2_tool_use.md) explains how agents execute the [six-step cycle in Section 2.2](../02_agent/2.2_work_loop.md). [Section 5.5](5.5_mcp_a2a.md) covers the protocols that connect agents to systems and support [collaboration](../02_agent/2.3_multi_agent.md) across platforms. [Section 5.6](5.6_security.md) focuses on technical defenses. [Section 9.5](../09_landing/9.5_trust_control.md) shows how to put them into practice on a project, [Section 12.1](../12_governance/12.1_risk_map.md) covers enterprise risk classification, and [Section 12.3](../12_governance/12.3_governance_system.md) covers enterprise AI governance. Each section in this chapter closes with the implications for managers.

No engineering background is necessary. Do not approve a proposal until the team can explain how the system works and under what conditions it can fail.
