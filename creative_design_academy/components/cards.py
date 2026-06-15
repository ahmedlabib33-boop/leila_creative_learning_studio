import streamlit as st

from .progress import completion_percent


def kpi(label, value):
    st.markdown(f"<div class='academy-kpi'><strong>{value}</strong><span>{label}</span></div>", unsafe_allow_html=True)


def module_card(module):
    tools = "".join(f"<span class='academy-pill'>{tool}</span>" for tool in module["core_tools"])
    st.markdown(
        f"""
        <div class="academy-module-card">
          <span class="academy-pill">Module {module["id"]}</span>
          <h4>{module["title"]}</h4>
          <p>{module["practice_project"]}</p>
          <div>{tools}</div>
          <p><strong>{completion_percent(module)}%</strong> complete</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(completion_percent(module))


def list_card(title, items, ordered=False):
    tag = "ol" if ordered else "ul"
    body = "".join(f"<li>{item}</li>" for item in items)
    st.markdown(f"<div class='academy-card-dark'><h3>{title}</h3><{tag}>{body}</{tag}></div>", unsafe_allow_html=True)


def prompt_card(prompt, module_title):
    st.markdown(
        f"""
        <div class="academy-card-light">
          <span class="academy-pill">{module_title}</span>
          <p>{prompt}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

