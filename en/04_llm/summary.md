## Chapter Summary

**A language model can always write a fluent continuation, but nothing guarantees that it is correct. Managers need to define the task clearly, verify the output, and match the model to the task.**

- **Mechanism and training (4.1).** A model predicts one token at a time. Its output varies, and its knowledge stops at its training data. Pretraining produces a base model, post-training teaches it to follow instructions, and reinforcement learning with verifiable rewards improves reasoning. Revisit any “AI can’t do this” conclusion every six months or so.
- **Delegation (4.2).** Clever wording matters less than it did. Defining the task, supplying context, and setting acceptance criteria still matter. Industry experience reaches the model as context.
- **Hallucinations (4.3).** Probabilistic generation, gaps in training data, and evaluations that reward guessing all contribute. Current technology cannot eliminate errors, but retrieval, tools, and workflow checks can manage them. At the start, require human review of every output where mistakes are costly.
- **Selection (4.4).** Capability, cost, and latency usually pull against one another. Match model tiers to tasks and control usage. Open-weight models trail the proprietary frontier by about four months on average (Epoch AI) and suit many private deployments, but check each license. A common access layer, a task-to-model map, and an internal evaluation set keep switching possible.

Chapter 5 examines how agents use reasoning, tools, knowledge, and memory to work around these limits, and what new risks follow.
