# EquiFlow: The Adaptive Financial Engine

## Production-Grade Agentic Engineering for Variable Incomes

### Google x Kaggle AI Agents Capstone Project 2026

---

> *"Every financial app was built for someone with a predictable salary slip.*
> *EquiFlow is built for the millions who don't have one.*
> 
> *It predicts next week's income before it's earned.*
> *It dynamically generates UI components when its agents negotiate.*
> *It leverages on-demand skills instead of bloated system prompts.*
> *And it does so with strict, policy-driven security.*
>
> *This isn't a chatbot. This is Agentic Engineering."*

**Tagline:** *Your income is variable. Your financial future shouldn't be.*

---

## TABLE OF CONTENTS

1. [The Problem: The Income Volatility Gap](#1-the-problem-the-income-volatility-gap)
2. [What EquiFlow Is](#2-what-equiflow-is)
3. [The Architecture: Vibe Coding in Production](#3-the-architecture-vibe-coding-in-production)
   - [A. Transparent Specialist Council (A2A Orchestration)](#a-transparent-specialist-council-a2a-orchestration)
   - [B. Generative Financial Dashboards (A2UI)](#b-generative-financial-dashboards-a2ui)
   - [C. Progressive Access Tiers (Agent Skills)](#c-progressive-access-tiers-agent-skills)
   - [D. Predictive Cashflow Modeling (MCP Server)](#d-predictive-cashflow-modeling-mcp-server)
4. [Security & Egress Governance (Policy Server)](#4-security--egress-governance-policy-server)
5. [Evaluation Strategy (EDD)](#5-evaluation-strategy-edd)
6. [Tech Stack](#6-tech-stack)

---

## 1. THE PROBLEM: THE INCOME VOLATILITY GAP

Most budgeting tools, financial literacy apps, and AI assistants operate on a fundamental assumption: **fixed monthly income**. For gig workers, freelancers, seasonal farmers, and independent contractors, this assumption breaks down.

When your income changes week to week, a fixed monthly budget is useless. Existing solutions treat the user as a passive recipient of generic advice. None of them *predict* cash flow, *dynamically adapt* to changing circumstances, or *build trust* through progressive interaction. 

EquiFlow bridges this gap.

---

## 2. WHAT EQUIFLOW IS

EquiFlow is an **intent-driven, multi-agent financial companion** designed using Google's Agentic Engineering paradigms. 

Rather than relying on a monolithic LLM prompt that tries to be a financial advisor, a budget planner, and a scheme navigator simultaneously, EquiFlow is a structured **Harness**. It uses specialized sub-agents, dynamic skills, and strict policy gates to provide safe, actionable financial guidance.

### Key Capabilities:
- **Proactive Budgeting:** Predicts next week's income range based on historical patterns and pre-allocates a suggested budget.
- **Transparent Risk Analysis:** When evaluating a loan or major purchase, multiple specialist agents analyze the request. If they disagree, the user sees the debate natively rendered in the UI.
- **Earned Trust:** The agent does not ask for full financial data on Day 1. It earns trust by providing generic value, then progressively unlocks deeper insights as the user shares more context.

---

## 3. THE ARCHITECTURE: VIBE CODING IN PRODUCTION

The core of EquiFlow is not a clever prompt; it is a robust, modular architecture built on the open standards taught in the Google Vibe Coding course.

### A. Transparent Specialist Council (A2A Orchestration)
Most multi-agent systems hide disagreements, providing a single, smoothed-over response. EquiFlow embraces conflict as a feature.

Using the **Agent-to-Agent (A2A)** protocol, our central Orchestrator delegates complex queries (e.g., "Should I take this ₹10,000 loan at 24% APR to pay rent?") to specialized domain agents:
1. **The Risk Evaluator:** Analyzes the default risk and warns about high APRs.
2. **The Opportunity Finder:** Looks for alternative solutions (e.g., government overdraft schemes).

If the Risk Evaluator issues a `CAUTION` but the Opportunity Finder suggests a `PROCEED (with alternative)`, the Orchestrator does not silently resolve it. It negotiates the state and presents both viewpoints explicitly to the user, ensuring the human remains the final arbiter.

### B. Generative Financial Dashboards (A2UI)
When the Specialist Council disagrees, reading a massive block of chat text is a poor user experience.

EquiFlow utilizes the **Agent-to-User Interface (A2UI)** standard (`a2ui-agent-sdk`). Instead of streaming raw Markdown or JSON, the Orchestrator emits an `<a2ui-json>` intent block. 
The client natively renders this intent as an interactive `ComparisonCard` component, placing the Risk Evaluator's warnings side-by-side with the Opportunity Finder's alternatives. 

When presenting the predicted budget, the agent generates a `ForecastChart` with sliders, allowing the user to actively modify their expected work hours and instantly see the impact on their budget.

### C. Progressive Access Tiers (Agent Skills)
To avoid *Context Rot*—the degradation of LLM performance when stuffed with too many instructions—EquiFlow utilizes **Progressive Disclosure** via **Agent Skills**.

We maintain a strictly governed `.agents/skills/` directory. For example:
- `analyze-loan-terms.md`: Loaded only when the user explicitly asks about borrowing money.
- `predict-cashflow.md`: Activated only after the user has engaged with the platform enough times to build a baseline "Trust Score" (stored in Session Memory).

This ensures our agent remains a lightweight generalist that flexes into specialist roles on-demand, paying the token cost only for the capability it actively needs.

### D. Predictive Cashflow Modeling (MCP Server)
EquiFlow does not give the LLM direct access to a database, nor does it rely on the LLM to perform complex mathematical forecasting.

Instead, we expose the data layer via the **Model Context Protocol (MCP)**.
Our `mcp_server.py` securely connects to the user's transaction history (mocked via SQLite) and external economic data. When the `predict-cashflow` skill is triggered, the agent calls the MCP tool, which runs a deterministic Exponential Weighted Moving Average (EWMA) algorithm locally. The tool returns the *results* to the agent, which then synthesizes the explanation.

---

## 4. SECURITY & EGRESS GOVERNANCE (POLICY SERVER)

Agentic systems possess ambient agency. To prevent "Confused Deputy" attacks or the inadvertent execution of hallucinated logic, EquiFlow enforces strict boundaries.

- **Ephemeral Sandboxing:** All dynamic logic executes in an isolated, kernel-level sandbox that resets between turns.
- **Semantic Gating (The Policy Server):** We implement a hybrid Policy Server (`policies.yaml`). A secondary LLM acts as an "Intelligent Referee," inspecting the intent behind every tool call. If an agent attempts to execute an irreversible action (e.g., "confirm budget allocation"), the Policy Server intercepts the request.
- **The Vibe Diff:** Before any state mutation, the Policy Server forces the agent to generate a plain-English "Vibe Diff" summary, requiring explicit, Human-In-The-Loop (HITL) approval.

---

## 5. EVALUATION STRATEGY (EDD)

An Agent Skill without a test is a hope, not a capability. EquiFlow is built using **Evaluation-Driven Development (EDD)**.

Before drafting any `SKILL.md`, we define strict JSON evaluation cases in the `eval/` directory.
- **Trajectory Testing:** We evaluate not just the final text output, but the *sequence of tool calls* (e.g., did the agent call the MCP server before making the recommendation?).
- **Red-Teaming:** We utilize adversarial probing to ensure the Policy Server successfully intercepts unauthorized data egress attempts.

---

## 6. TECH STACK

- **Agent Runtime:** Google Agent Development Kit (ADK) / Agents CLI
- **Tool Integration:** Model Context Protocol (MCP) (Python SDK)
- **Generative UI:** `a2ui-agent-sdk` with React frontend components
- **Interoperability:** Agent-to-Agent (A2A) Protocol
- **Evaluation:** `agenteval` for trajectory and intent scoring

---

*EquiFlow is not just an application; it is an interoperable, secure, and progressively intelligent system built for the next generation of software engineering.*
