import json
from app.models.plan import Plan

def save_plan(db,goal,plan):

    db_plan = Plan(
        goal = goal,
        plan_json=json.dumps(plan)

    )

    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan