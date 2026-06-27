from typing import TypedDict, Dict, Any

from langgraph.graph import StateGraph, END

from app.agents.coo_agents import generate_plan
from app.agents.risk_agent import generate_risks
from app.agents.assignment_agent import assign_task
from app.agents.kpi_agent import generate_kpis


# -----------------------------
# Shared State
# -----------------------------
class COOState(TypedDict):
    goal: str
    plan: Dict[str, Any]
    risks: Dict[str, Any]
    assignments: Dict[str, Any]
    kpis: Dict[str, Any]


# -----------------------------
# Create Workflow
# -----------------------------
workflow = StateGraph(COOState)


# -----------------------------
# Planner Node
# -----------------------------
def planner_node(state: COOState) -> COOState:

    plan = generate_plan(state["goal"])

    state["plan"] = plan

    return state


# -----------------------------
# Risk Node
# -----------------------------
def risk_node(state: COOState) -> COOState:

    risks = generate_risks(state["goal"])

    state["risks"] = risks

    return state


# -----------------------------
# Assignment Node
# -----------------------------
def assignment_node(state: COOState) -> COOState:

    assignments = []
    for project in state["plan"]["projects"]:
        for task  in project["tasks"]:
            result = assign_task(
                task["title"],
                task["description"]
            )
            assignments.append({
                "task": task["title"],
                "owner":result["owner"],
                "reason":result["reason"]
            })
    state["assignments"] = assignments
    return state

# -----------------------------
# KPI Node
# -----------------------------
def kpi_node(state: COOState) -> COOState:

    kpis = generate_kpis(state["goal"])

    state["kpis"] = kpis

    return state


# -----------------------------
# Register Nodes
# -----------------------------
workflow.add_node(
    "planner",
    planner_node
)

workflow.add_node(
    "risk",
    risk_node
)

workflow.add_node(
    "assignment",
    assignment_node
)

workflow.add_node(
    "kpis",
    kpi_node
)


# -----------------------------
# Workflow
# -----------------------------
workflow.set_entry_point("planner")

workflow.add_edge(
    "planner",
    "risk"
)

workflow.add_edge(
    "risk",
    "assignment"
)

workflow.add_edge(
    "assignment",
    "kpis"
)

workflow.add_edge(
    "kpis",
    END
)


# -----------------------------
# Compile Graph
# -----------------------------
graph = workflow.compile()