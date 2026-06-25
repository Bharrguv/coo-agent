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

def get_all_plans(db):
        plans = db.query(Plan).all()
        result = []

        for plan in plans:
             result.append({
                  "id":plan.id,
                  "goal":plan.goal,
                  "plan":json.loads(plan.plan_json)
             })
        return result 

def get_plan_by_id(db,plan_id):
    plan = (
            db.query(Plan)
            .filter(Plan.id == plan_id)
             .first()
         
    )

    if not plan:
         return None
    
    return{
         "id": plan.id,
         "goal":plan.goal,
         "plan": json.loads(plan.plan_json)
    }

