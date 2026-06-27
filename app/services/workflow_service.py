from app.workflows.coo_graph import graph

def execute_workflow(goal:str):
    result = graph.invoke(
        {
            "goal": goal
        }
    )
    return result