## Quantitative Case Answers and Grading Guidelines

Each answer corresponds to one set of machine-readable inputs. A correct result accounts for only half the score. The remaining points cover the formula, calculation method, and explanation of limitations.

### TCO-01

`TCO = Implementation + Data preparation + Monthly model fees × 36 + Monthly platform fees × 36 + Annual operating costs × 3`

`= 600,000 + 400,000 + 30,000 × 36 + 20,000 × 36 + 480,000 × 3 = 4,240,000 yuan`.

The problem excludes compensation for errors, regulatory penalties, reputational damage, and the costs of controlling these risks. An actual project proposal should include them for the specific use case. Grouped into the [four cost categories](../07_value/7.3_cost_benefit.md), implementation comes to 2,400,000 yuan (including model and platform fees), data to 400,000 yuan, and operations to 1,440,000 yuan. Data is the smallest of the three categories counted here. Reviewers should ask whether the estimate omits cleaning historical data, standardizing definitions, or business staff time.

### NPV-01

`NPV = -1,200,000 + 500,000/1.1 + 650,000/1.1² + 750,000/1.1³ = 355,221.64 yuan`.

If the cash flow and discount rate assumptions hold, the positive NPV clears the financial hurdle considered in isolation. The project must still pass separate reviews of whether the projected cash flows will materialize, whether the data is ready, whether the project meets compliance requirements, and whether it can scale.

### BE-01

Monthly net benefit `= 180,000 - 60,000 = 120,000 yuan`. Since `800,000 / 120,000 = 6.67`, the project first breaks even in **month 7**. At a monthly net benefit of 120,000 yuan, the first 7 months generate 840,000 yuan, exceeding the initial investment by 40,000 yuan. If benefits rise gradually and the cumulative shortfall over the first 7 months is no more than 40,000 yuan, the project still breaks even in month 7. The break-even month is delayed only if the shortfall exceeds 40,000 yuan.

### EL-01

`Expected loss = 0.08 × 2,000,000 + 0.03 × 5,000,000 + 0.20 × 300,000 = 370,000 yuan/year`.

The expected value is useful for annual budgeting, but it obscures the risk of rare, severe losses. A single data breach would cost 5,000,000 yuan, about 13.5 times the expected value. The company still needs to specify a loss limit per incident, human review requirements, insurance coverage or reserves, and conditions that trigger shutdown and exit.

### Suggested Scoring

Each problem is worth 10 points: 3 for the formula and calculation method, 3 for substitution and arithmetic, 2 for the conclusion, and 2 for key assumptions or limitations. Methodological errors include treating projected benefits as realized cash flows, omitting operating costs, or expressing a probability as a percentage and then dividing it by 100 again.
