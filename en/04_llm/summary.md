## Chapter Summary

A model’s design affects the work it can perform, the errors it makes, and the cost of using it.

- **Generation.** Predicting the next token teaches a model patterns in grammar, factual associations, and reasoning. A likely continuation can still be inaccurate.
- **Training.** Pretraining develops a base model. Post-training improves instruction following and shapes the model’s behavior. Since late 2024, developers have increasingly used reinforcement learning with verifiable rewards. By mid-2026, advanced reasoning was common in flagship models.
- **Scale.** Scaling laws help predict training loss. Performance on particular tasks can appear to change abruptly, sometimes because of how it is measured. Retest earlier judgments after about six months.
- **Delegation.** Define the task, supply relevant context, and specify who will verify the result and how.
- **Hallucinations.** Probabilistic generation, gaps in training data, and incentives to guess can all produce errors. Retrieval, external tools, and independent evaluation help manage the risk.
- **Selection.** Match each task to a model’s capabilities, cost, and response time. Flagship models can cost 10 to 100 times as much per token as lightweight alternatives. On the benchmarks covered by the 2026 AI Index, open-weight models trailed proprietary flagships by several months to two years. DeepSeek and Qwen offer options for private deployment. A common gateway, task-specific model choices, and an internal evaluation set make switching easier.

These properties give managers a basis for deciding how much work to delegate and how much review to require.

Chapter 5 examines the technology agents use to reason, retrieve information, and act on a company’s behalf.
