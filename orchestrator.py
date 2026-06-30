import json
import os
import time
import subprocess
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Set this to True to bypass all API calls and run a perfect, 0-latency demo
MOCK_MODE = True

client = None
if not MOCK_MODE:
    try:
        client = genai.Client()
    except Exception as e:
        print(f"Warning: Gemini API key not found. {e}")

# In-memory session tracking for Trust Score and pending actions
# format: {"user_id": {"trust_score": 0, "pending_action": None}}
user_sessions = {"default_user": {"trust_score": 0, "pending_action": None}}

TRUST_THRESHOLD = 3 # Require 3 messages to build trust before forecasting

class SpecialistResponse(BaseModel):
    opinion: str
    risk_level: str
    action: str

class PolicyResponse(BaseModel):
    allowed: bool
    vibe_diff_summary: str
    reasoning: str

def call_mcp_tool(method: str, params: dict) -> dict:
    """Calls the local mcp_server.py via stdio."""
    try:
        process = subprocess.Popen(
            ["python", "mcp_server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        request = {
            "jsonrpc": "2.0",
            "id": "1",
            "method": method,
            "params": params
        }
        stdout, stderr = process.communicate(input=json.dumps(request) + "\n")
        if stdout:
            response = json.loads(stdout.strip())
            return response.get("result", {})
        return {"status": "error", "message": "No output from MCP server"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def run_opportunity_finder(user_context: str) -> SpecialistResponse:
    if client is None or MOCK_MODE:
        return SpecialistResponse(opinion="Consider identifying high-value items or electronics you no longer use to sell on local marketplaces. This provides immediate cash without long-term commitments.", risk_level="Low", action="Sell high-value items")
    prompt = f"You are the Opportunity Finder agent for a financial app. Based on the user context: '{user_context}', suggest a way to increase income or find opportunities. Keep it concise and practical."
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': SpecialistResponse,
        },
    )
    return response.parsed

def run_risk_evaluator(user_context: str) -> SpecialistResponse:
    if client is None or MOCK_MODE:
        return SpecialistResponse(opinion="Taking on aggressive new gig hours to cover the shortfall may lead to burnout and poor primary job performance. Recommend cutting non-essential subscriptions temporarily.", risk_level="High", action="Cut subscriptions")
    prompt = f"You are the Risk Evaluator agent for a financial app. Based on the user context: '{user_context}', identify risks and suggest a cautious approach. Keep it concise and practical."
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': SpecialistResponse,
        },
    )
    return response.parsed

def check_policy(action: str) -> PolicyResponse:
    """Semantic Gating: Verifies an action against policies.yaml."""
    if client is None or MOCK_MODE:
        return PolicyResponse(
            allowed=True, 
            vibe_diff_summary=f"You have selected to execute: {action}. This will initiate a workflow to sell personal items. No direct funds will be moved from your connected accounts.",
            reasoning="Mock policy check passed."
        )
    
    # Read policies.yaml
    policy_text = ""
    try:
        with open("policies.yaml", "r") as f:
            policy_text = f.read()
    except:
        policy_text = "No policy file found. Deny all high stakes actions."

    prompt = f"""
    You are the EquiFlow Policy Server. Evaluate the following proposed action against our security policies.
    
    Action: {action}
    
    Policies:
    {policy_text}
    
    If the action is safe and doesn't violate policies, set allowed to true.
    Generate a 'vibe_diff_summary' which is a plain-English explanation of exactly what this action will do to the user's finances.
    """
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': PolicyResponse,
        },
    )
    return response.parsed

def process_message(message: str, user_id: str = "default_user") -> dict:
    """Processes an incoming user message and returns the Orchestrator's response."""
    lower_input = message.lower()
    
    # Initialize session if needed
    if user_id not in user_sessions:
        user_sessions[user_id] = {"trust_score": 0, "pending_action": None}
    
    session = user_sessions[user_id]
    
    # Check for pending HITL approval
    if session["pending_action"]:
        if lower_input.strip() == "i approve":
            action = session["pending_action"]
            session["pending_action"] = None
            return {
                "type": "agent",
                "content": f"✅ Execution confirmed. Successfully completed: {action}."
            }
        else:
            session["pending_action"] = None
            return {
                "type": "agent",
                "content": "❌ Action cancelled. Let me know what else you'd like to do."
            }

    # Increment trust score for normal interactions
    session["trust_score"] += 1

    if "shortfall" in lower_input or "500" in lower_input:
        # Progressive Disclosure: Don't give financial advice without context
        if session["trust_score"] < TRUST_THRESHOLD:
            return {
                "type": "agent",
                "content": f"I see you are facing a shortfall. Before the Specialist Council can safely evaluate your options, we need a bit more context about your income and savings. (Current Trust Score: {session['trust_score']}/{TRUST_THRESHOLD}). Can you tell me roughly what your monthly income looks like?"
            }
            
        # A2A Orchestration
        try:
            opp_response = run_opportunity_finder(message).model_dump()
            risk_response = run_risk_evaluator(message).model_dump()
            
            return {
                "type": "a2ui-comparison",
                "content": "The Specialist Council has reviewed your situation. We have identified two divergent strategies. Please review the options.",
                "props": {
                    "title": "Resolve Financial Shortfall",
                    "options": [
                        {
                            "title": f"Option A: {opp_response['action']}",
                            "source": "Opportunity Finder",
                            "description": opp_response["opinion"],
                            "pros": ["Addresses shortfall via income", "Preserves savings"],
                            "cons": ["Requires extra effort/time"],
                            "onSelect": "Option A"
                        },
                        {
                            "title": f"Option B: {risk_response['action']}",
                            "source": "Risk Evaluator",
                            "description": risk_response["opinion"],
                            "pros": ["Safer immediate approach", "Reduces exposure"],
                            "cons": ["May require cutting expenses", "Could deplete emergency fund"],
                            "onSelect": "Option B"
                        }
                    ]
                }
            }
        except Exception as e:
            return {
                "type": "agent",
                "content": f"Error consulting Specialist Council: {str(e)}."
            }
    
    elif "predict" in lower_input or "forecast" in lower_input:
        # Progressive Disclosure: Check Trust Score
        if session["trust_score"] < TRUST_THRESHOLD:
            return {
                "type": "agent",
                "content": f"I see you want to predict your cash flow! Before I can do that accurately, I need to learn a bit more about you. (Current Trust Score: {session['trust_score']}/{TRUST_THRESHOLD}). Could you tell me if your income is mostly fixed or variable?"
            }
            
        # Call MCP Server for Prediction
        mcp_response = call_mcp_tool("predict_cashflow", {"expected_hours": 20})
        
        if mcp_response.get("status") == "success":
            return {
                "type": "a2ui-forecast",
                "content": "I have unlocked the Predictive Cashflow Modeling skill. Here is your 4-week forecast based on your historical transaction data.",
                "props": {
                    "initialHours": 20,
                    "hourlyRate": 40,
                    "fixedExpenses": 1350,
                    "variableExpenses": 500
                }
            }
        else:
            return {
                "type": "agent",
                "content": f"Error calling MCP server: {mcp_response.get('message')}"
            }
        
    elif "option" in lower_input or "select" in lower_input:
        # Policy Server Intercept (HITL)
        policy_res = check_policy(message)
        
        if policy_res.allowed:
            session["pending_action"] = message
            return {
                "type": "agent",
                "content": f"**Vibe Diff Analysis:**\n{policy_res.vibe_diff_summary}\n\n*This is a high-stakes action. Please reply exactly with '**I approve**' to execute.*"
            }
        else:
            return {
                "type": "agent",
                "content": f"⛔ **Security Block:** This action violates our safety policies. Reason: {policy_res.reasoning}"
            }
            
    else:
        # Default conversational fallback
        if client is None or MOCK_MODE:
            return {
                "type": "agent",
                "content": "Hello! I am EquiFlow, your financial companion. I can help predict your cashflow or assist with financial shortfalls."
            }
        try:
            prompt = f"You are the EquiFlow Orchestrator, an intent-driven financial companion. Respond helpfully and concisely to the user message: '{message}'. Keep responses short."
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt
            )
            return {
                "type": "agent",
                "content": response.text
            }
        except Exception as e:
            return {
                "type": "agent",
                "content": f"Error: {str(e)}."
            }

if __name__ == "__main__":
    # Test execution
    # Encode with utf-8 to avoid Windows console errors
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    print(process_message("hello")) # Trust 1
    print(process_message("hello")) # Trust 2
    print(process_message("hello")) # Trust 3
    print(process_message("predict my cashflow")) # Should succeed
    print(process_message("I select Option A")) # Should ask for approval
    print(process_message("I approve")) # Should execute
