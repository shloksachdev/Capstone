# EquiFlow: The Adaptive Financial Engine

![EquiFlow Architecture](https://raw.githubusercontent.com/shlok/EquiFlow/main/equiflow_architecture.png) *Replace with actual image path when publishing*

**EquiFlow** is a production-grade, multi-agent financial companion designed specifically for gig-economy workers and freelancers who navigate volatile, variable income streams. Built utilizing the core principles of **Agentic Engineering**, EquiFlow moves beyond simple chatbots by orchestrating a secure, intent-driven financial workspace powered by Generative UI and strict policy-based governance.

---

## 🏗️ Core Architecture & Features

This project was built for the **Google x Kaggle AI Agents: Vibe Coding Capstone**, strictly implementing the 5-day curriculum:

*   **Agent-to-Agent (A2A) Orchestration:** When a user faces a financial shortfall, EquiFlow triggers an internal "Specialist Council." Dedicated agents (e.g., the *Opportunity Finder* and *Risk Evaluator*) debate divergent strategies—such as picking up extra gig hours versus cutting variable expenses—and dynamically render a **Comparison Card (A2UI)** for the user to make an informed decision.
*   **Progressive Disclosure & Trust Laddering:** To prevent hallucinations and unsafe financial advice, EquiFlow utilizes an Adaptive Trust Ladder. High-stakes capabilities, such as predicting future cash flow, remain locked until the user has provided sufficient contextual data and met a conversational trust threshold. 
*   **Semantic Gating (The Policy Server):** EquiFlow implements a strict, LLM-powered Policy Server to evaluate all user requests against a `policies.yaml` security framework. Any attempt to execute a high-stakes action triggers a semantic intercept, forcing the agent to generate a plain-English "Vibe Diff" summary and demanding explicit Human-in-the-Loop (HITL) approval (`"I approve"`) before execution.
*   **MCP Integration:** Predictive modeling and historical transaction analysis are securely offloaded to a specialized local Model Context Protocol (MCP) server, ensuring secure sandboxing of quantitative operations.
*   **Eval-Driven Development (EDD):** Agent skills and semantic intercepts are rigorously evaluated against expected trajectories defined in `eval/eval_cases.json`.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- A Google Gemini API Key (`GEMINI_API_KEY`)

### Backend Setup
1. Clone the repository and navigate to the root directory.
2. Install the required Python packages:
   ```bash
   pip install fastapi uvicorn pydantic google-genai python-dotenv
   ```
3. Create a `.env` file in the root directory and add your API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
4. Start the FastAPI Orchestrator:
   ```bash
   python app.py
   ```

### Frontend Setup
1. Open a new terminal and navigate to the `frontend/` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the React development server:
   ```bash
   npm run dev
   ```
4. Open your browser to `http://localhost:5173` to interact with EquiFlow.

---

## 🧪 Testing the Agentic Capabilities

Once both servers are running, try the following prompts to trigger specific Agentic Design Patterns:

1. **Test Progressive Disclosure:** Immediately type `"Predict my cashflow"`. The agent will refuse because your Trust Score is 0.
2. **Build Trust:** Type `"Hello"` three times to build your conversational trust score.
3. **Trigger the MCP Server:** Now type `"Predict my cashflow"`. The agent will call the MCP tool and generate an interactive `A2UI-Forecast` component.
4. **Trigger A2A Negotiation:** Type `"I have a 500 shortfall"`. The Orchestrator will spawn the Opportunity Finder and Risk Evaluator agents, resulting in an `A2UI-Comparison` component.
5. **Trigger the Policy Server (Semantic Gate):** Type `"I select Option A"`. The Policy Server will intercept the high-stakes request, check `policies.yaml`, and force you to explicitly type `"I approve"` before execution.

---

## 📜 License
MIT License
