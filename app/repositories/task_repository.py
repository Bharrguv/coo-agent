from app.models.task import Task

def save_task(
    db,
    plan_id,
    title,
    description,
    priority,
    owner
):
    task = Task(
        plan=plan_id,
        title=title,
        description=description,
        priority=priority,
        owner=owner,
    )

    db.add(task),
    db.commit()
    db.refresh(task)

    return task

def get_all_task(db):
    return db.query(Task).all()



def get_task_by_id(db,task_id):
    return(
        db.query(Task)
        .filter(Task.id==task_id)
        .first()
    )


def complete_task(db,task_id):
    task = get_task_by_id(db,task_id)

    if not task:
        return None

    task.completed = True

    db.commit()
    db.refresh(task)

    return task

def assign_owner(db,task_id,owner):
    task = get_task_by_id(db,task_id)

    if not task:
        return None

    task.owner = owner

    db.commit()
    db.refresh(task)

    return task