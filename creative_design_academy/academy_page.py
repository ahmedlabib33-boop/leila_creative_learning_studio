import pandas as pd
import streamlit as st

from creative_design_academy.components.cards import kpi, list_card, module_card, prompt_card
from creative_design_academy.components.layout import academy_hero, inject_academy_css
from creative_design_academy.components.progress import checklist_key, completed_steps, completion_percent, overall_completion, step_key
from creative_design_academy.components.video_player import render_video_resources
from creative_design_academy.components.visual_blocks import render_visual
from creative_design_academy.data.modules import MODULES, NAV_ITEMS, NOTES
from creative_design_academy.exporters.word_exporter import export_master_index, export_module_docx
from creative_design_academy.exporters.zip_exporter import export_full_zip


def _module_by_nav(nav_item):
    if nav_item.startswith("Module "):
        module_id = int(nav_item.split(" ")[1])
        return next(module for module in MODULES if module["id"] == module_id)
    return None


def _search_records():
    records = []
    for module in MODULES:
        for field in ["title", "practice_project"]:
            records.append({"type": field, "module": module["title"], "text": str(module[field])})
        for name in ["skills", "tutorial_steps", "prompt_bank", "common_mistakes", "pro_tips"]:
            for item in module[name]:
                records.append({"type": name, "module": module["title"], "text": item})
        for title, url in module["videos"]:
            records.append({"type": "video", "module": module["title"], "text": title, "url": url})
        for provider, url in module["courses"].items():
            records.append({"type": "course", "module": module["title"], "text": provider, "url": url})
    return records


def _global_search():
    query = st.text_input("Search modules, prompts, videos, courses, and skills", key="academy_search")
    if not query:
        return
    matches = [record for record in _search_records() if query.lower() in record["text"].lower() or query.lower() in record["module"].lower()]
    st.markdown(f"**{len(matches)} results**")
    for record in matches[:24]:
        link = f"<br><a href='{record.get('url')}' target='_blank'>Open resource</a>" if record.get("url") else ""
        st.markdown(
            f"""
            <div class="academy-card-light">
              <span class="academy-pill">{record["type"]}</span>
              <h4>{record["module"]}</h4>
              <p>{record["text"]}</p>
              {link}
            </div>
            """,
            unsafe_allow_html=True,
        )


def _download_docx_button(module):
    if st.button(f"Generate Word Report - Module {module['id']}", key=f"academy_word_{module['id']}", width="stretch"):
        path = export_module_docx(module)
        st.success(f"Generated {path.name}")
        st.download_button(
            "Download Word Report",
            data=path.read_bytes(),
            file_name=path.name,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            key=f"academy_dl_{module['id']}",
            width="stretch",
        )


def render_dashboard():
    st.markdown("<div class='academy-card-dark'><h3>Dashboard</h3><p>Track progress across all 10 modules and move from beginner tool control into portfolio-ready presentation.</p></div>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi("Overall Completion", f"{overall_completion(MODULES)}%")
    with c2:
        kpi("Modules", "10")
    with c3:
        kpi("Prompt Bank Items", str(sum(len(m["prompt_bank"]) for m in MODULES)))
    with c4:
        kpi("Video Resources", str(sum(len(m["videos"]) for m in MODULES)))

    rows = []
    for module in MODULES:
        rows.append({"Module": module["title"], "Completion": completion_percent(module), "Tools": ", ".join(module["core_tools"])})
    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)

    cols = st.columns(2)
    for idx, module in enumerate(MODULES):
        with cols[idx % 2]:
            module_card(module)


def render_module(module):
    st.markdown(
        f"""
        <div class="academy-card-dark">
          <span class="academy-pill">Module {module["id"]}</span>
          <h2>{module["title"]}</h2>
          <p><strong>Core tools:</strong> {", ".join(module["core_tools"])}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    done, total = completed_steps(module)
    st.progress(completion_percent(module), text=f"Module completion: {completion_percent(module)}% ({done}/{total} lessons complete)")

    left, right = st.columns([1.08, .92])
    with left:
        list_card("Learning Objectives", module["objectives"])
        list_card("Skill Roadmap", module["skills"])
        st.markdown("<div class='academy-card-dark'><h3>Step-by-Step Beginner Tutorial</h3>", unsafe_allow_html=True)
        for idx, step in enumerate(module["tutorial_steps"]):
            checked = st.checkbox(step, key=step_key(module["id"], idx))
            state = "Complete" if checked else "Practice"
            st.markdown(f"<div class='academy-step'><b>{idx + 1}</b><div><strong>{state}</strong><br>{step}</div></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.markdown("<div class='academy-card-dark'><h3>Visual Explanation</h3></div>", unsafe_allow_html=True)
        render_visual(module)
        list_card("Detailed Feature Explanations", module["feature_explanations"])

    list_card("Practice Project", [module["practice_project"]])

    c1, c2 = st.columns(2)
    with c1:
        list_card("Beginner Mistake Checklist", module["common_mistakes"])
    with c2:
        list_card("Professional Upgrade Checklist", module["pro_tips"])

    st.markdown("<div class='academy-card-dark'><h3>Feature Checklist</h3></div>", unsafe_allow_html=True)
    feature_cols = st.columns(2)
    for idx, skill in enumerate(module["skills"]):
        with feature_cols[idx % 2]:
            st.checkbox(skill, key=checklist_key(module["id"], skill))

    st.markdown("<div class='academy-card-dark'><h3>AI Prompt / Workflow Bank</h3></div>", unsafe_allow_html=True)
    for prompt in module["prompt_bank"]:
        prompt_card(prompt, module["title"])

    st.markdown("<div class='academy-card-dark'><h3>Video Learning Section</h3><p>Videos are linked as current searches or official learning resources when embeddable playback is not guaranteed.</p></div>", unsafe_allow_html=True)
    render_video_resources(module["videos"])

    rows = "".join(f"<li><a href='{url}' target='_blank'>{provider}</a></li>" for provider, url in module["courses"].items())
    st.markdown(f"<div class='academy-card-dark'><h3>Free / Low-Cost Course Links</h3><ul>{rows}</ul></div>", unsafe_allow_html=True)
    for note in NOTES:
        st.markdown(f"<div class='academy-warning'>{note}</div>", unsafe_allow_html=True)

    if module.get("portfolio_roadmap"):
        list_card("Final Portfolio Roadmap", module["portfolio_roadmap"])
    _download_docx_button(module)


def render_practice_projects():
    st.markdown("<div class='academy-card-dark'><h2>Practice Projects</h2><p>Every project is output-based. Finish one practical result before moving forward.</p></div>", unsafe_allow_html=True)
    for module in MODULES:
        prompt_card(module["practice_project"], f"Module {module['id']}: {module['title']}")


def render_prompt_library():
    st.markdown("<div class='academy-card-dark'><h2>Prompt Library</h2><p>Copy exact prompts or workflow instructions for AI image generation, critique, and design planning.</p></div>", unsafe_allow_html=True)
    for module in MODULES:
        for prompt in module["prompt_bank"]:
            prompt_card(prompt, f"Module {module['id']}: {module['title']}")


def render_video_library():
    st.markdown("<div class='academy-card-dark'><h2>Video Library</h2><p>Open the recommended beginner tutorials, playlists, and official learning resources.</p></div>", unsafe_allow_html=True)
    for module in MODULES:
        st.subheader(f"Module {module['id']}: {module['title']}")
        render_video_resources(module["videos"])
    for note in NOTES:
        st.markdown(f"<div class='academy-warning'>{note}</div>", unsafe_allow_html=True)


def render_course_links():
    st.markdown("<div class='academy-card-dark'><h2>Course Links</h2><p>Search links are used where exact free access cannot be guaranteed.</p></div>", unsafe_allow_html=True)
    for module in MODULES:
        rows = "".join(f"<li><a href='{url}' target='_blank'>{provider}</a></li>" for provider, url in module["courses"].items())
        st.markdown(f"<div class='academy-card-light'><h3>Module {module['id']}: {module['title']}</h3><ul>{rows}</ul></div>", unsafe_allow_html=True)
    for note in NOTES:
        st.markdown(f"<div class='academy-warning'>{note}</div>", unsafe_allow_html=True)


def render_export_center():
    st.markdown("<div class='academy-card-dark'><h2>Export Center</h2><p>Generate Word documents for individual modules or a complete ZIP package with all 10 modules and a master index.</p></div>", unsafe_allow_html=True)
    module = st.selectbox("Choose module for Word export", MODULES, format_func=lambda item: f"Module {item['id']}: {item['title']}")
    _download_docx_button(module)
    if st.button("Generate Master Index", width="stretch"):
        path = export_master_index(MODULES)
        st.success(f"Generated {path.name}")
        st.download_button("Download Master Index", path.read_bytes(), path.name, mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document", width="stretch")
    if st.button("Generate Full ZIP Package", width="stretch"):
        path = export_full_zip(MODULES)
        st.success(f"Generated {path.name}")
        st.download_button("Download ZIP Package", path.read_bytes(), path.name, mime="application/zip", width="stretch")


def render_academy_page():
    inject_academy_css()
    academy_hero()
    st.markdown("<div class='academy-shell'>", unsafe_allow_html=True)
    _global_search()
    nav_col, body_col = st.columns([.22, .78])
    with nav_col:
        st.markdown("<div class='academy-sidebar'><div class='academy-sidebar-title'>Academy Navigation</div>", unsafe_allow_html=True)
        current = st.radio("Academy Navigation", NAV_ITEMS, key="academy_nav", label_visibility="collapsed")
        st.markdown("</div>", unsafe_allow_html=True)
    with body_col:
        if current == "Dashboard":
            render_dashboard()
        elif current == "Practice Projects":
            render_practice_projects()
        elif current == "Prompt Library":
            render_prompt_library()
        elif current == "Video Library":
            render_video_library()
        elif current == "Course Links":
            render_course_links()
        elif current == "Export Center":
            render_export_center()
        else:
            render_module(_module_by_nav(current))
    st.markdown("</div>", unsafe_allow_html=True)
