## Quick Reference: Decision Tools and Frameworks

This guide turns the decision frameworks from across the book into ten tools you can use in meetings. Each includes only tables, checklists, and decision criteria. The source sections give the reasoning and case studies. Use the table below to find the tool you need.

| Tool | Question to answer in the meeting | Source |
|---|---|---|
| 2×2 Use Case Decision Template | Should we pursue this use case? Should we build or buy? | [10.4](../10_strategy/10.4_decision_matrix.md) |
| Cost-Benefit Checklist and Three Budget Tiers | How do we run the numbers? How much should we expect to spend? | [7.3](../07_value/7.3_cost_benefit.md), [7.4](../07_value/7.4_budget.md) |
| Five-Step Checklist for Getting Started | How do we launch our first pilot? | [9.4](../09_landing/9.4_five_steps.md) |
| Four Principles for Trust and Control | How much of our day-to-day business can we entrust to AI? | [9.5](../09_landing/9.5_trust_control.md) |
| Five Vendor Questions and Three Contract Nonnegotiables | Who should we work with? How should we negotiate? | [6.3](../06_ecosystem/6.3_sourcing.md) |
| Four-Part Data Readiness Assessment | Is our data up to the job? | [9.2](../09_landing/9.2_data_readiness.md) |
| Three Stop Signals and a Predefined Exit Plan | When should we stop? How do we exit? | [9.6](../09_landing/9.6_exit_discipline.md) |
| One-Page Board Briefing | How do we explain the financial results to the board and capital markets? | [10.5](../10_strategy/10.5_pacing_reporting.md), [11.5](../11_org_talent/11.5_personal_action.md) |
| Three Tests for Genuine Needs | Is this need worth addressing? | [7.5](../07_value/7.5_real_vs_fake.md) |
| Six-Part Governance Agreement Checklist | Who is accountable for AI’s impact on people? How do we verify that requirements are met? | [12.1](../12_governance/12.1_risk_map.md), [12.3](../12_governance/12.3_governance_system.md) |

### 2×2 Use Case Decision Template

Source: [10.4 The 2×2 Framework for Use Case Decisions](../10_strategy/10.4_decision_matrix.md). Place each candidate use case in one of the four quadrants. Deciding where it belongs is itself a strategic discussion. Positions change over time, so reassess all use cases every six months.

The two axes:

| Axis | Questions | Criteria for placement |
|---|---|---|
| Horizontal: Verifiability | Can we verify the results? Is there a measurable KPI, and can we roll back? | Decision criteria 3 and 4 |
| Vertical: Strategic impact | Does the use case draw on data that gives us a competitive advantage? Does it affect a core process? | Decision criteria 1 and 2 |

The four quadrants:

| Quadrant | Position | Action | Typical use cases |
|---|---|---|---|
| Buy off the shelf | Low impact × Verifiable | Use established tools. Deploy quickly, keep switching easy, and avoid deep vendor lock-in. | Meeting minutes, first drafts of documents, general-purpose Q&A |
| Retain control | High impact × Verifiable | Build and control the data, rules, and evaluation in-house. Models and tools can be bought. Never outsource the whole system as a black box. | Risk management using proprietary data, pricing, core production scheduling |
| Defer | Low impact × Hard to verify | Hold off on investment. Add the use case to a watchlist for periodic review. | Showcase applications built to follow a trend |
| Run a small pilot | High impact × Hard to verify | Run a limited pilot and track the data closely. Invest more only if it works. Otherwise, exit. | New ventures that could change the business model |

Four decision criteria (a yes to either 1 or 2 means high impact, and only a yes to both 3 and 4 means verifiable. No KPI, or no way back, counts as a no. If you do not even know which it is, revisit [10.2](../10_strategy/10.2_right_question.md) to clarify the use case):

1. Does it draw on data that gives us a competitive advantage? (Vertical axis)
2. Does it affect a core process? (Vertical axis)
3. Do we have quantifiable KPIs? (Horizontal axis)
4. Can we roll back if something goes wrong? (Horizontal axis)

In joint development with a vendor, keep control of data, processes, and evaluation. For contract terms, see the three contract nonnegotiables below.

### Cost-Benefit Checklist and Three Budget Tiers

Sources: [7.3 Four Types of Costs Versus Three Types of Benefits](../07_value/7.3_cost_benefit.md), [7.4 Budget Ranges](../07_value/7.4_budget.md). Use this checklist to review any AI budget or return on investment estimate. Include all four cost categories in the denominator. Distinguish the three levels of benefits in the numerator. Compare the total with the three budget tiers to spot unusual quotes.

Four cost categories, in no fixed order of size:

| Cost | What it covers | What to watch for |
|---|---|---|
| ① Implementation | Model usage or licensing, application development, system integration | The most visible item in a quote, but not the whole investment |
| ② Data | Cleaning, governance, integration, access rights review | Grows as the data foundation gets weaker and often exceeds the others (see [9.2](../09_landing/9.2_data_readiness.md)) |
| ③ Operations | Monitoring, evaluation, version updates, knowledge base maintenance, human spot checks | The easiest to underestimate. Overlooking it can turn a promising pilot into a loss as deployment expands. |
| ④ Risk | Compensation claims, regulatory penalties, security incidents, reputational damage | Treat these as tail risks. Set aside reserves as an insurer would, and never assume zero cost. |

Three types of benefits, in increasing order of potential value: **Cost savings** materialize fastest and make a good first objective and a useful benchmark for cutting losses. **Faster turnaround** often delivers more value than labor savings. To see that value, translate shorter cycles into business outcomes such as close rates or loss exposure. **Revenue growth and stronger competitive barriers** offer the greatest upside and take the longest to achieve. Once realized, they are the hardest for competitors to match.

Two principles for running the numbers: Use a full life-cycle view (calculate cumulative results over roughly three years and avoid extrapolating from the first month). Distinguish expenses from assets (data governance investments can serve multiple use cases, so the cost allocated to each falls as the number of use cases grows). Three common errors are comparing cost savings with initial implementation costs alone (which systematically overstates ROI), omitting operating costs, and assigning zero cost to risk. After launch, review the **cost per accepted outcome** every month: the sum of all four cost categories divided by the number of business outcomes that passed acceptance review in the same period.

Quick reference for the three budget tiers (rough benchmarks as of mid-2026 for enterprise projects in China built on existing foundation models. Do not use these figures as the basis for a quote):

| Tier | Budget range (RMB) | Time frame | Main spending categories |
|---|---|---|---|
| Pilot | Tens of thousands to hundreds of thousands of yuan | 2–6 weeks | Tool subscriptions, limited integration, time from key business staff |
| Expansion | Hundreds of thousands to millions of yuan | Often more than 9 months at large enterprises; about 90 days at the best-performing midsize companies (interview sample) | Data governance, process redesign, security, evaluation |
| Deployment at scale | Millions to tens of millions of yuan per year | Ongoing operations | Platform, dedicated teams, ongoing evaluation and compliance |

Each transition requires a review. From pilot to expansion, ask, “Can we measure the benefits? Are the data gaps known and fixable within the Tier 2 budget?” From expansion to deployment at scale, ask, “Do the unit economics work? Can we reuse these capabilities across use cases?” This step also requires the three signals in [10.5](../10_strategy/10.5_pacing_reporting.md). If the project fails a review, follow the [exit procedure](../09_landing/9.6_exit_discipline.md).

Three budget questions: Can you derive model API fees from task volume, tokens per task, and unit price, and how does the total change if usage doubles? Are data engineering and staffing listed separately, with a named owner for each? Do the costs of moving from pilot to production (security hardening, compliance reviews, and evaluation systems) and of ongoing operations each have an amount? If model and software licenses dominate the budget, check for omissions first.

### Five-Step Checklist for Getting Started

Source: [9.4 Five Steps to Get Started](../09_landing/9.4_five_steps.md). Check off each item at the approval meeting for the first pilot. Resolve any open items before launching.

- [ ] **Choose a use case**: Look for the most labor-intensive, repetitive work whose results you can verify. Apply the task criteria ([2.4](../02_agent/2.4_scenarios.md): a process you can map and results you can verify) and the economic criteria ([7.5](../07_value/7.5_real_vs_fake.md): frequent, structured, and auditable). Complete the quick data assessment in [9.2](../09_landing/9.2_data_readiness.md). For the first pilot, rule out use cases where errors do serious harm, then choose the one with the best data over the one with the highest potential value. (Warning sign: Starting with a complex, strategically important use case.)
- [ ] **Start with off-the-shelf tools**: Spend two or three weeks and a small budget answering one question: “Does this work for the use case?” After validation, use [10.4](../10_strategy/10.4_decision_matrix.md) to decide whether to build or buy. (Warning sign: Approving an in-house platform project first.)
- [ ] **Put one person in charge**: Choose a key member of the business team who knows the work and is willing to experiment. The pilot tests business value, not technical feasibility. (Warning sign: Handing the pilot over to IT or outsourcing it to a vendor.)
- [ ] **Set a modest, measurable goal**: Write down a measurable target and a baseline at project approval, for a step the pilot can change, such as “Cut the time to draft a quote from half a day to half an hour.” (Warning sign: A vague goal such as “improve efficiency.”)
- [ ] **Expand if it works, stop if it doesn’t**: If the pilot succeeds, take its data, evaluation sets, and access rules into an adjacent use case. If it fails, follow the rules for cutting losses in [9.6](../09_landing/9.6_exit_discipline.md). (Warning sign: Persisting after failure, or carrying over the method but not the assets after success.)

One additional step: Before approving a team’s pilot, managers should spend half a day using an off-the-shelf agent product to complete a small, real task and personally verify the output (see [10.1](../10_strategy/10.1_first_user.md)).

### Four Principles for Trust and Control

Source: [9.5 Trust and Control: Manage AI Like a New Hire](../09_landing/9.5_trust_control.md). Review these principles when a pilot moves into production and whenever you consider granting more authority.

| Principle | How to apply it |
|---|---|
| Keep a human on the loop | People make the decisions at critical points. At first, a person signs off on all external commitments, financial transactions, and compliance-sensitive outputs. Once there is a track record, release items automatically only within limits people have approved. |
| Apply least privilege | Grant only the permissions the current task requires. Use read-only access whenever possible, cap transaction amounts, and restrict tools to an explicit allowlist. |
| Make every step traceable, and reversible where possible | Log every action for traceability. Provide an undo mechanism or a cooling-off period for high-risk actions. |
| Start small and build trust | Begin with small use cases whose results you can verify. Use recorded accuracy and incident rates to decide whether to grant more authority. |

Four corresponding levels of authority (advance only when evaluation set pass rates meet the threshold. Moving from L1 to L2 also depends on the first-pass approval rate in item-by-item review, and from L2 to L3 on the pass rate in spot checks. Automatically drop one level if metrics deteriorate or an incident occurs):

| Level | Division of responsibilities |
|---|---|
| L0 | AI makes recommendations only. People carry them out. |
| L1 | AI performs the work. A person reviews and approves each item before release. |
| L2 | AI acts automatically. People review a specified percentage of cases. |
| L3 | AI acts automatically. Only exceptions go to people. |

### Five Vendor Evaluation Questions and Three Contract Nonnegotiables

Source: [6.3 Vendor Selection and Negotiation](../06_ecosystem/6.3_sourcing.md). Use these questions in vendor meetings and contract reviews. The guiding principle is to buy when you can, know how to verify what you buy, and set your own standards for verification.

Five evaluation questions:

| Topic | What to ask | What to obtain |
|---|---|---|
| Industry references | Can we contact customers in the same industry and of comparable size? | Contact them and ask how the system was actually performing six months after launch. If the vendor has only a demo and no customers, price the offering as an experimental product. |
| Data ownership | Who owns the business data, annotations, and conversation logs the project generates? | Establish whether the vendor will use the data to serve other customers, including competitors. |
| Portability | Can we export prompts, knowledge bases, evaluation sets, and workflow configurations? Can we switch models? | Lock-in may be acceptable, but its price must be explicit. Factor switching costs into the current quote. |
| Pricing structure | Is pricing subscription-based, usage-based, or project-based? Does it include data preparation, operations, and maintenance? | Ask for the total cost of ownership over one year and three years, not just the initial quote. |
| Exit terms | What are the terms for returning and deleting data, supporting the transition, and delivering documentation? | Put all terms in the contract. Do not engage a vendor unwilling to spell out how you can leave. |

Three contract nonnegotiables (retain control of all three regardless of the approach): **Data**—the contract must establish your ownership of the original business data and the knowledge assets accumulated during the project. **Processes**—require documentation of the business logic that your team can understand and take with it. Do not let the vendor turn the process into a black box. **Evaluation authority**—your company leads the work of setting acceptance criteria, preparing evaluation sets, and running tests. The vendor’s own test scores cannot serve as the basis for payment.

Three requirements for proof-of-concept (POC) acceptance: Use real business samples with sensitive information masked (decline the vendor’s demo set). Put quantitative KPIs in the agreement in advance. Limit the POC to four to eight weeks and make an explicit decision at the end to proceed, adjust, or terminate. Negotiate for two additional terms: Credit POC fees toward the full contract, and retain ownership of the data and evaluation sets from the POC.

### Four-Part Data Readiness Assessment

Source: [9.2 Data Readiness](../09_landing/9.2_data_readiness.md). Use this table after shortlisting a use case and before approving the project. Work backward from the use case to identify the minimum dataset. Assess only that dataset, address its weakest point, and proceed as soon as it meets the need. Avoid building a comprehensive data platform first.

| Dimension | Question | How to address a gap |
|---|---|---|
| Existence | Do we have records of the critical steps? | Improve data collection. Use forms for key actions and have systems log them. |
| Availability | The records exist, but can we retrieve them? | Centralize and integrate. Digitize paper records, move isolated spreadsheets into databases, and connect system interfaces. |
| Quality | Is the data accurate, current, and consistent in its definitions? | Clean and govern the data. Remove duplicates, correct errors, standardize definitions, and update regularly. |
| Rights | Can we use the data legally and in compliance with applicable requirements for personal information, contractual authorization, and cross-border transfers? | Protect sensitive data and establish usage rights. Apply privacy safeguards, secure contractual authorization, and choose an appropriate deployment model (see [6.4](../06_ecosystem/6.4_deployment.md)). |

Each failed check calls for a specific remedy. You do not need to start over. For personal information or data covered by contracts, settle usage rights before centralizing and cleaning the data. If the data gap is clearly too large, return the use case to the candidate pool and move on to the next one.

### Three Stop Signals and a Predefined Exit Plan

Source: [9.6 The Discipline of Cutting Losses](../09_landing/9.6_exit_discipline.md). Complete the exit plan at project approval. At review meetings, check only for the agreed signals to avoid debating the rules on the spot. Stopping a project proactively is part of portfolio management, not a failure.

Set the following terms at project approval, when everyone is most likely to be objective:

- [ ] Time limit: Fix the duration of the experiment (e.g., 2–6 weeks) and the review intervals in advance. Require a review at the end. A pilot that misses its target but is still improving steadily may be extended once. If it misses again, stop. If the target is unmet and results are no longer improving, stop even if the KPI is above its floor.
- [ ] KPI floor: Using the measurable targets set in [9.4](../09_landing/9.4_five_steps.md), specify the performance threshold below which a review for possible termination is required.
- [ ] Cost limit: Set a ceiling on the cost per accepted outcome, generally no higher than the cost of having people do the same work. For projects aimed at speed or revenue, base it on the expected incremental gross profit.
- [ ] Contract terms with any outside vendor: Establish data ownership, require delivery of project assets (prompts, evaluation sets, and process documentation), and include a penalty-free exit clause.
- [ ] Explicitly assign the authority to stop the project to the business owner. Neither the vendor nor the project team with the most invested in the effort should hold that authority.

Three stop signals (initiate the exit procedure if any one appears. After a serious incident or a breach of a compliance red line, reduce authority or suspend the system without waiting for a review):

| Signal | How to assess it |
|---|---|
| Costs remain out of control | The cost per accepted outcome exceeds its limit and does not fall for two consecutive review periods. Isolated overruns do not count. |
| Quality falls short with no sign of a turnaround | KPIs fall below the floor, or pass rates on evaluation sets or spot checks ([6.5](../06_ecosystem/6.5_evaluation.md)) fall below the acceptance threshold, with no improvement for two consecutive review periods. |
| The assumptions behind the use case change | The business changes direction, new regulations change compliance costs, or an upgrade to a general-purpose product covers what the custom solution was built to do. |

After stopping the project, retain four assets and write a one-page review (targets versus actual results, signals that triggered the decision, an inventory of assets, and recommendations for the next use case). The four assets are governed data, evaluation sets, process knowledge (a list distinguishing what AI can reliably deliver from what requires human oversight), and people who have completed a full pilot cycle. Hand over the same assets when a pilot meets its targets. “We are still accumulating assets” is not a reason to continue.

### One-Page Board Briefing

Sources: The reporting guidelines come from [10.5 Pacing Investment and Explaining the Numbers to the Board](../10_strategy/10.5_pacing_reporting.md), and the four sections—problem, pilots, data, and next steps—from [11.5](../11_org_talent/11.5_personal_action.md). Keep the briefing to one page and avoid overstating the case. The U.S. Securities and Exchange Commission continues to pursue “AI washing,” or exaggerating AI capabilities.

| Section | What to include | Reporting guidelines |
|---|---|---|
| Problem | The business problem the investment addresses, the portfolio’s current stage (pilot, expansion, or deployment at scale), the corresponding budget range ([7.4](../07_value/7.4_budget.md)), and the modest, measurable target and baseline for this stage | Focus on the pace of investment rather than the vision. Specific targets make progress auditable. |
| Pilots | A portfolio view showing how many pilots are underway and where each falls in the 2×2 matrix ([10.4](../10_strategy/10.4_decision_matrix.md)) | Make multiple small, reversible bets. Be cautious with large, irreversible commitments. |
| Data | Present the numbers using [four cost categories and three types of benefits](../07_value/7.3_cost_benefit.md). Agree on definitions and calculation methods with the CFO beforehand. | Distinguish figures already reflected in the income statement from operating metrics. Do not assign a dollar value to hours saved until they translate into changes in headcount, capacity, or revenue. |
| Next steps | Invest more or stop. Moving from pilot to expansion requires only the first review. Deployment at scale also requires all three signals: numbers that work, with a cost per accepted outcome below the human baseline or incremental gross profit that covers all costs (verified by the CFO), a working use case (verified by the business owner), and data readiness (verified by the data owner). Follow the predefined signals for stopping ([9.6](../09_landing/9.6_exit_discipline.md)). | Describe decisions to stop in portfolio terms: “Of seven pilots, we stopped three based on predefined signals, retained the data and evaluation sets, and concentrated resources on the two that proved viable. The other two are still in their trial period.” |

An AI portfolio in which no project has ever been stopped should concern the board. It usually means no one is rigorously verifying the results.

### Three Tests for Genuine Needs

Source: [7.5 Real Opportunities and Imagined Needs](../07_value/7.5_real_vs_fake.md). Assess capabilities first, then economics. For use cases that pass both screens, use the 2×2 matrix to decide whether to build or buy. Include hard-to-verify use cases too. Defer low-impact cases and consider a small pilot for high-impact ones. Where the workflow is hard to specify but the result can be checked, have AI produce drafts and let a person finalize them. Both screens are mandatory before production.

The two screens:

| Criteria | Question answered | Source |
|---|---|---|
| Task criteria: A process you can map and results you can verify | Can AI do it? | [2.4](../02_agent/2.4_scenarios.md) |
| Economic criteria: Frequent, structured, and auditable | Is it worth doing? | [7.5](../07_value/7.5_real_vs_fake.md) |

The three economic tests:

| Test | What to ask | What it determines |
|---|---|---|
| Frequency | How many times a year does this process run, and what does each run net? | Scale of benefits: Repetition spreads fixed costs over more cases and feeds the data flywheel. |
| Structure | Are the inputs, outputs, and rules clear? | Cost: The less standardized the work, the harder it is to control implementation and operating costs. |
| Auditability | Is there a record of the process, and can we trace errors and assign responsibility? | Risk limits: Without an audit trail, there is no way to estimate risk costs. |

Four common examples of false needs: Letting a language model make investment decisions directly (fails the second and third tests). A showcase project built solely for a demo (its only output is a press release). An “all-purpose assistant” with no clear scope (if you can ask it anything, you cannot verify everything it does). A large platform launched before the data is ready (spending a full-scale deployment budget to learn what a pilot could tell you).

Screening out a use case does not rule it out permanently. Model capabilities and costs change every year. Periodically rescreen the list of false needs. When several use cases pass, start with those whose results are easy to verify and whose errors do little harm (see [7.5](../07_value/7.5_real_vs_fake.md) for the ranking method).

### Six-Part Governance Agreement Checklist

Sources: [12.1 Mapping Agent Risks](../12_governance/12.1_risk_map.md) and [12.3 Enterprise AI Governance](../12_governance/12.3_governance_system.md). For each use case, record the owner, metric, evidence, and action to take when a threshold is reached for every item at project approval, at launch, and whenever you increase the agent’s authority. Do not proceed to the next stage if any field is blank. Repeat the review when the model, data, or intended use changes.

| Dimension | Question | Evidence / Action |
|---|---|---|
| Stakeholder impact | Who benefits, who is harmed, and who bears the cost of errors? | Impact inventory and records of reviews involving affected groups: ______ |
| Fairness | Can we explain differences in pass rates, false rejection rates, and quality across groups? | Metrics, thresholds, and person responsible for corrective action: ______ |
| Accessibility | Does the system work with assistive technologies and for users with limited digital skills? Is a human alternative available? | Test records and channel for human assistance: ______ |
| Appeals | Can users learn the reason for a decision and obtain a human review within a specified time? | Channel, SLA, and location of audit records: ______ |
| Prohibited uses | Which decisions, data, and tools must never be entrusted to AI? | Policy prohibitions and technical controls that enforce them: ______ |
| Exit mechanisms | How can users opt out? How can the system switch to reduced functionality, shut down, roll back, or migrate? | Trigger thresholds and date of the most recent drill: ______ |

### A Suggested Workflow

Use the ten tools in sequence, from initial idea to post-project review. Start with the **three tests** to screen use cases. Place both qualifying and hard-to-verify use cases in the **2×2 matrix** to decide whether to proceed and who should lead. For the use cases you select, complete the **four-part data readiness assessment**, then launch with the **five-step checklist**. When working with outside vendors, negotiate using the **five questions and three nonnegotiables**. Draft the **six-part governance agreement** at project approval and verify each part when the pilot moves into production. After that, use the **four principles** to grant authority gradually. Throughout the project, use the **cost-benefit checklist** to verify costs and benefits and the **three budget tiers** to control spending. If a **stop signal** is triggered, follow the predefined exit plan. Brief the board quarterly using the **one-page briefing**.
