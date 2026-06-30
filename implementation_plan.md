# EquiFlow: The Adaptive Financial Engine

This document outlines the implementation plan for **EquiFlow**, a Capstone project designed for the Google x Kaggle "Vibe Coding" competition. EquiFlow is an intent-driven financial companion tailored for individuals with variable, seasonal, or gig-based incomes. 

The architecture strictly adheres to the **Agentic Engineering** paradigms taught in the course, utilizing the Google Agent Development Kit (ADK), Model Context Protocol (MCP), Agent-to-Agent (A2A) orchestration, Generative UI (A2UI), and strict Policy Servers.

> [!IMPORTANT]  
> ## User Review Required
> Please review the proposed architecture below. Specifically, confirm if the shift from traditional state-machines (like LangGraph) to the **A2A (Agent-to-Agent)** and **A2UI** protocols aligns with your vision for the project.

> [!NOTE]  
> ## Open Questions
> 1. For the **Predictive Cashflow Modeling**, should we mock the historical transaction data using a local SQLite database (via an MCP Server), or would you prefer to integrate a live third-party API?
> 2. What specific frontend framework (React, Flutter, etc.) do you plan to use for rendering the **A2UI** components?

---

## Proposed Architectural Changes

The following components translate high-level product features into strict, compliant Agentic Engineering patterns.

### 1. Transparent Specialist Council (A2A Orchestration)
*Inspired by: The Debate Engine*

Instead of building a bespoke routing layer with Python conditionals, we will implement the **A2A Protocol**. 
- **The Orchestrator:** The primary agent interacts with the user.
- **The Specialists:** It delegates complex financial queries to independent, specialized agents (e.g., the `Risk Evaluator` and the `Opportunity Finder`).
- **The Protocol:** If the sub-agents provide conflicting recommendations, the Orchestrator does not silently override them. It negotiates using A2A and explicitly presents the diverging viewpoints to the user.

### 2. Generative Financial Dashboards (A2UI)
*Inspired by: Chat-heavy user experiences*

We will utilize the `a2ui-agent-sdk` to generate interactive components rather than relying on massive text walls.
- When the Specialist Council disagrees, the Orchestrator emits an `<a2ui-json>` block requesting the frontend to render a `ComparisonCard` component.
- When cash flow is predicted, the agent generates an interactive `ForecastChart` where the user can drag sliders to adjust their expected hours worked. 
- **Benefit:** Keeps the context window small and provides a vastly superior user experience.

### 3. Progressive Access Tiers (Spec-Driven Agent Skills)
*Inspired by: The Adaptive Trust Ladder*

Rather than hardcoding a state machine in Python, we will use **Progressive Disclosure** via **Agent Skills**.
- We will create a `.agents/skills/` directory containing skills like `request-financial-history.md` and `unlock-predictive-modeling.md`.
- These skills will only trigger based on conversational milestones stored in the agent's **Session Memory**.
- **Benefit:** Follows the "Write Software, Not Rules" paradigm and prevents context rot by only loading trust-escalation logic when the user is ready.

### 4. Predictive Cashflow Modeling (MCP Server)
*Inspired by: Income Volatility Forecasting*

- We will expose the data layer using the **Model Context Protocol (MCP)**.
- We will build an `mcp_server.py` that grants the agent access to user transaction history (mocked) and external economic indicators.
- **Benefit:** Abstracting the data layer into an MCP server ensures the agent remains a lightweight reasoning engine, decoupled from database logic.

### 5. Zero-Trust Security & Egress Governance (Policy Server)
*Inspired by: General Privacy Claims*

We will implement the **7-Pillar Security Architecture** from the course.
- **Sandboxing:** All dynamically generated code for cash flow prediction runs in an ephemeral execution environment.
- **Semantic Gating (Policy Server):** We will include a `policies.yaml` file. A secondary, specialized LLM acts as an "Intelligent Referee," verifying that the agent's intent matches the user's before executing any high-stakes tool (e.g., executing a budget reallocation).
- **The Vibe Diff:** Before any state-mutating action is taken, the agent presents a plain-English summary of the proposed changes, requiring explicit Human-In-The-Loop (HITL) approval.

---

## Verification Plan

### Automated Tests (Eval-Driven Development)
We will follow Evaluation-Driven Development (EDD) by writing JSON evaluation cases before the Agent Skills.
- **Trajectory Testing:** We will use `agenteval` to ensure the agent selects the correct sequence of tools (e.g., querying the MCP server *before* making a recommendation).
- **Security Probing:** We will run scripted red-team suites to ensure the agent correctly refuses to bypass the Policy Server gates.

### Manual Verification
- We will run the Orchestrator locally and verify that conflicting sub-agent opinions successfully trigger the A2UI generative rendering of a Comparison Card in the UI client.
