import streamlit as st


def step_key(module_id, index):
    return f"academy_m{module_id}_step_{index}"


def checklist_key(module_id, name):
    safe = "".join(ch.lower() if ch.isalnum() else "_" for ch in name)[:40]
    return f"academy_m{module_id}_feature_{safe}"


def completed_steps(module):
    total = len(module["tutorial_steps"])
    done = sum(1 for idx in range(total) if st.session_state.get(step_key(module["id"], idx), False))
    return done, total


def completion_percent(module):
    done, total = completed_steps(module)
    return round((done / total) * 100) if total else 0


def overall_completion(modules):
    if not modules:
        return 0
    return round(sum(completion_percent(module) for module in modules) / len(modules))

