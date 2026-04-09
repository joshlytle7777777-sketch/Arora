# scheduler.py — Phases 145, 157, 158, 186, 187, 200
# Task queue, multi-loop scheduler, budget enforcement, pause/resume.

import time

task_queue = []
SCHEDULER_CONTROL = {"paused": False}


def enqueue(task: dict):
    task_queue.append({**task, "queued_at": time.time()})


def pop_next():
    return task_queue.pop(0) if task_queue else None


def pause_scheduler():
    SCHEDULER_CONTROL["paused"] = True
    return {"ok": True, "paused": True}


def resume_scheduler():
    SCHEDULER_CONTROL["paused"] = False
    return {"ok": True, "paused": False}


def scheduler_control_state():
    return dict(SCHEDULER_CONTROL)


def should_stop(cycles_run: int, max_cycles: int,
                last_tick_ok: bool, operator_halt: bool = False) -> dict:
    """
    Continuous mode stop conditions. Operator halt checked first.
    """
    if operator_halt:            return {"stop": True,  "reason": "OPERATOR_HALT"}
    if cycles_run >= max_cycles: return {"stop": True,  "reason": "MAX_CYCLES_REACHED"}
    if last_tick_ok is False:    return {"stop": True,  "reason": "TICK_FAILED"}
    return {"stop": False, "reason": "CONTINUE"}
