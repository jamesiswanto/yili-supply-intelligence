
# Yili Supply Intelligence

### AI-Agent-Supported Supply Chain Decision System

An interactive supply chain decision-support prototype designed to address raw milk oversupply, demand uncertainty, production allocation, and supplier coordination challenges in the dairy industry.

Developed as part of the Global Supply Chain Management course in the Master of International Business (MIB) program at Asia Europe Business School (AEBS), East China Normal University (ECNU).

---

## Project Access

| Resource | Link |
|---|---|
| Live Interactive Dashboard | [Streamlit Application](https://yili-supply-intelligence-mrrg3wergkfx4jiys4rwmj.streamlit.app/) |
| Computational Methodology | [Google Colab Notebook](https://colab.research.google.com/drive/1DBhnlVLSD00qeQtiW4q6OToXjQFZLyeP) |
| Application Source Code | [GitHub Repository](https://github.com/jamesiswanto/yili-supply-intelligence) |

---

## 1. Business Problem

Yili faces a structural supply chain challenge caused by the mismatch between relatively inflexible raw milk supply and changing consumer demand.

Key challenges include:

- Long-term supplier contracts.
- Continuous biological milk production.
- Distorted distributor demand signals.
- Declining demand for ambient milk.
- Excess inventory and industrial milk powder accumulation.
- Production and cold-chain capacity limitations.

The proposed solution aims to improve supply chain decision-making rather than eliminate oversupply immediately.

---

## 2. Proposed AI-Agent Solution

Yili Supply Intelligence integrates three interconnected agents into a coordinated decision-support system.

| Agent | Methodology | Responsibility |
|---|---|---|
| Agent A — Demand Sensing | Linear regression | Forecast consumer demand and identify order discrepancies. |
| Agent B — Allocation Optimization | Linear programming | Determine the most economically beneficial feasible use of surplus raw milk. |
| Agent C — Farm Coordination | Rule-based logic | Detect persistent demand mismatches and recommend supplier reviews. |
| Human Decision Control | Human-in-the-loop | Review recommendations and handle operational exceptions. |

### Decision-Making Workflow

```mermaid
flowchart TD
    A[Supply Chain Data] --> B[Agent A: Demand Sensing]
    B --> C[Agent B: Allocation Optimization]
    B --> D[Agent C: Farm Coordination]
    C --> E{Feasible Allocation?}
    E -->|Yes| F[Human Review and Approval]
    E -->|No| G[Escalate to Management]
    D --> F
    F --> H[Performance Monitoring]
    H --> A
```

The system combines forecasting, mathematical optimization, supplier coordination, and managerial oversight within a single workflow.

---

## 3. Application Features

- Interactive supply chain scenario simulation.
- Consumer demand forecasting.
- Distributor order-gap detection.
- Raw milk surplus identification.
- Constrained production allocation.
- Financial contribution analysis.
- Cold-chain capacity evaluation.
- Supplier coordination recommendations.
- Seven predefined business scenarios.
- Customizable operational and financial inputs.
- Simulated human approval.
- Infeasibility detection and escalation.

---

## 4. Mathematical Optimization

The Allocation Agent uses linear programming to maximize expected operating contribution.

### Objective Function

Maximize:

$$
Z = \sum_{i=1}^{n} m_i x_i
$$

Where:

- Z = Total expected operating contribution.
- x_i = Raw milk allocated to production route i.
- m_i = Expected net contribution per tonne for route i.

### Supply Constraint

$$
\sum_{i=1}^{n} x_i = S
$$

Where S represents available surplus raw milk.

### Capacity Constraints

$$
0 \leq x_i \leq U_i
$$

Where U_i represents the maximum feasible allocation to each production route.

The model considers:

- Available raw milk supply.
- Additional market demand.
- Plant processing capacity.
- Cold-chain capacity.
- Product contribution margins.
- Confirmed core production requirements.

The optimization problem is solved using SciPy's HiGHS linear programming solver.

---

## 5. Base-Case Simulation

The base case represents a hypothetical weekly supply chain planning scenario.

### Input Assumptions

| Parameter | Value |
|---|---:|
| Total raw milk supply | 1,000 tonnes |
| Distributor orders | 600 tonnes |
| Forecast ambient milk requirement | 450 tonnes |
| Other confirmed requirements | 400 tonnes |
| Usable ambient inventory | 0 tonnes |
| Available surplus | 150 tonnes |

### Optimized Allocation

| Production Route | Powder-Only Benchmark | Optimized Allocation |
|---|---:|---:|
| Chilled milk | 0 t | 60 t |
| Cheese and cream | 0 t | 50 t |
| Industrial powder | 150 t | 40 t |
| **Total surplus allocated** | **150 t** | **150 t** |

All quantities represent raw milk input equivalents rather than finished-product weights.

### Financial Results

| Indicator | Simulated Result |
|---|---:|
| Powder-only operating contribution | RMB -30,000 |
| Optimized operating contribution | RMB 90,000 |
| Incremental operating contribution | RMB 120,000 |
| Raw milk redirected to alternative products | 110 tonnes |
| Reduction in powder-bound raw milk | 73.3% |

These results are based on hypothetical operational and financial assumptions, not actual Yili performance.

---

## 6. Scenario Testing

Seven scenarios are included to evaluate the system under different market and operational conditions.

| Scenario | Business Condition | Incremental Contribution |
|---|---|---:|
| Base | Favorable alternative product demand | RMB 120,000 |
| Weak alternative demand | Reduced demand for chilled milk and cheese | RMB 32,000 |
| No alternative demand | No additional demand for alternative products | RMB 0 |
| High cold-chain cost | Reduced chilled milk profitability | RMB 60,000 |
| Cold-chain bottleneck | Limited refrigerated distribution capacity | RMB 80,000 |
| Severe ambient decline | Greater raw milk surplus | RMB 120,000 |
| Insufficient processing capacity | No feasible production allocation | Human escalation |

The results demonstrate that the system adapts to changing demand, profitability, and operational constraints.

When no additional economic opportunity exists, the model does not artificially generate financial benefits. When no feasible solution exists, it escalates the issue to human management.

---

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Statistical forecasting and numerical computation |
| SciPy | Linear programming and optimization |
| Pandas | Data processing and presentation |
| Matplotlib | Data visualization |
| Streamlit | Interactive management dashboard |
| Google Colab | Computational methodology and reproducibility |
| GitHub | Source code management |
| Streamlit Community Cloud | Web application deployment |

No external LLM API or GPU is required.

---

## 8. Repository Structure

```text
yili-supply-intelligence/
├── app.py
├── engine.py
├── requirements.txt
├── README.md
└── LICENSE
```

| File | Description |
|---|---|
| app.py | Streamlit application interface and interactive dashboard. |
| engine.py | Core forecasting, optimization, supplier coordination, and agent orchestration functions. |
| requirements.txt | Required Python dependencies. |
| README.md | Project documentation. |
| LICENSE | MIT License. |

### Core Computational Functions

| Function | Responsibility |
|---|---|
| demand_agent() | Forecast demand and identify distributor order discrepancies. |
| allocation_agent() | Solve the constrained surplus allocation problem. |
| farm_agent() | Evaluate persistent demand mismatches. |
| run_agents() | Coordinate the agents and return decision-support results. |

The separation of the computational engine and application interface improves maintainability and reproducibility.

---

## 9. Installation and Local Deployment

### Step 1: Clone the repository

```bash
git clone -b development https://github.com/jamesiswanto/yili-supply-intelligence.git
cd yili-supply-intelligence
```

### Step 2: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the application

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

---

## 10. How to Use the Application

1. Select a predefined business scenario.
2. Review or modify the historical sales observations.
3. Adjust raw milk supply, distributor orders, and usable inventory.
4. Configure additional product demand.
5. Adjust plant and cold-chain capacities.
6. Modify hypothetical product contribution margins.
7. Run the simulation.
8. Review demand forecasts and allocation recommendations.
9. Evaluate the financial comparison against the powder-only benchmark.
10. Review supplier coordination alerts.
11. Simulate approval of feasible recommendations.

The application reports infeasible production plans when available capacity cannot satisfy the modeled requirements.

---

## 11. Academic and Strategic Relevance

The proposed solution applies several fundamental supply chain management concepts:

| Concept | Application |
|---|---|
| Bullwhip Effect | Reducing demand information distortion. |
| Demand-Driven Supply Chain | Aligning production with consumer requirements. |
| Constrained Optimization | Maximizing economic contribution within operational constraints. |
| Supply Chain Agility | Responding to changing market conditions. |
| Supply Chain Integration | Coordinating demand planning, production, and suppliers. |
| Sales and Operations Planning (S&OP) | Supporting coordinated managerial decisions. |
| Human-in-the-loop AI | Maintaining human oversight and accountability. |

The value of the proposed system lies in integrating forecasting, optimization, and supplier coordination into an accessible decision-support workflow.

A conventional optimization system using identical inputs and constraints could produce the same mathematical allocation. The prototype does not claim that AI inherently outperforms traditional optimization.

---

## 12. Limitations

This application is an academic proof of concept rather than a production-ready enterprise system.

Key limitations include:

- Synthetic operational and financial data.
- Hypothetical product contribution margins.
- Simplified production and distribution constraints.
- No explicit modeling of detailed manufacturing yields or co-products.
- No detailed shelf-life or food safety scheduling.
- Limited modeling of demand uncertainty.
- Simplified supplier coordination rules.
- No integration with actual Yili enterprise systems.
- Exclusion of AI implementation and maintenance costs.
- No autonomous production, procurement, or contract execution.

Further validation using actual company data is required before commercial implementation.

---

## 13. Future Development

Potential improvements include:

- Integration with actual consumer sell-through data.
- Advanced demand forecasting models.
- Probabilistic and stochastic optimization.
- Multi-period production planning.
- Plant-level production optimization.
- Detailed shelf-life and perishability constraints.
- Supplier contract optimization.
- ERP and S&OP system integration.
- Automated performance monitoring.
- Real-world pilot testing and ROI evaluation.

---

## 14. References

Lee, H. L., Padmanabhan, V., & Whang, S. (1997).
Information distortion in a supply chain: The bullwhip effect.
Management Science, 43(4), 546–558.
https://doi.org/10.1287/mnsc.43.4.546

Müller et al. (2025).
Comparing an artificial intelligence planner with traditional optimization methods: A case study in the dairy industry.
Algorithms, 18(4), 219.
https://doi.org/10.3390/a18040219

Tabassi, E. (2023).
Artificial Intelligence Risk Management Framework (AI RMF 1.0).
National Institute of Standards and Technology.
https://doi.org/10.6028/NIST.AI.100-1

SciPy Linear Programming Documentation:
https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html

Streamlit Documentation:
https://docs.streamlit.io/

Google Colaboratory:
https://colab.research.google.com/

---

## 15. Academic Project Information

**Project:** Yili Supply Intelligence

**Course:** Global Supply Chain Management

**Program:** Master of International Business (MIB)

**Business School:** Asia Europe Business School (AEBS)

**University:** East China Normal University (ECNU)

**Location:** Shanghai, China

**Year:** 2026

**Developer:** James Siswanto

---

## License

This repository is distributed under the MIT License. See the LICENSE file for details.

## Disclaimer

This project was developed exclusively for academic and educational purposes.

It is not affiliated with, endorsed by, or officially implemented by Yili Group. All simulated operational and financial results are hypothetical and should not be interpreted as verified company performance, financial forecasts, or investment advice.
