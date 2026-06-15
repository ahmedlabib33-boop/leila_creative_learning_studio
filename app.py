from datetime import datetime
from pathlib import Path
import os

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv

from modules.database import (
    ROOT, init_db, table, execute, scalar, setting, set_setting,
    add_daily_log, reset_data, connect,
)
from modules.app_config import (
    APP_NAME, STUDENT_NAME, DEVELOPER_CREDIT, DEFAULT_GOAL, DEFAULT_LEVEL,
    DEFAULT_DAILY_MINUTES, DEFAULT_DEEPSEEK_MODEL, APP_COPY, SLIDE_TITLES,
    LEVEL_OPTIONS, TASK_DIFFICULTY_OPTIONS, WEEKLY_DIFFICULTY_OPTIONS,
    MOOD_OPTIONS, THEME_OPTIONS, TASK_STATUSES, PORTFOLIO_CATEGORIES,
    DESIGN_TOOLS, FILE_TYPES, IMAGE_TYPES, CANVA_SKILLS, CANVA_WORKSHEET_FIELDS,
    PHOTOPEA_CHECKLIST, IBISPAINT_SKILLS, DRAWING_CHALLENGES, PHOTOSHOP_SKILLS,
    CHARACTER_AREAS, COLOR_OPTIONS, COACH_MODES, EVALUATION_LABELS,
    DEMO_WEEKLY_MINUTES, DEMO_EVALUATION, TOOL_CONNECTIONS,
)
from modules.seed_data import seed_if_needed
from modules.learning_content import ROADMAP, PRINCIPLES, WEEKLY_PLAN, LEARNING_CYCLE, PROMPT_FORMULA
from modules.ui_components import (
    inject_css, hero_banner, metric_card, module_card, task_card,
    principle_comparison_card, motivational_box, score_badge, guided_studio,
    tool_connection_panel, tool_account_panel, lesson_block, editable_canvas,
)
from modules.evaluation import calculate_overall, readiness, feedback_from_scores
from modules.ai_coach import improve_prompt, generate_feedback, generate_weekly_plan, generate_character_idea, fallback_response, get_api_key
from modules.ai_coach import get_openai_key, get_deepseek_key, get_provider_config
from modules.portfolio import write_portfolio_report
from creative_design_academy.academy_page import render_academy_page

load_dotenv()
ICON_PATH = Path(__file__).resolve().parent / "assets" / "logo_placeholder.png"
st.set_page_config(page_title=APP_NAME, page_icon=str(ICON_PATH), layout="wide")
init_db()
seed_if_needed()
inject_css()


def progress_percent():
    total = scalar("SELECT COUNT(*) FROM tasks")
    done = scalar("SELECT COUNT(*) FROM tasks WHERE status IN ('Evaluated','Improved','Added to Portfolio')")
    return round(done / total * 100, 1) if total else 0


def charts():
    modules = table("""
        SELECT m.module_name, m.main_tool,
        AVG(CASE WHEN t.status IN ('Evaluated','Improved','Added to Portfolio') THEN 100 ELSE 15 END) progress
        FROM modules m LEFT JOIN tasks t ON t.module_id=m.id GROUP BY m.id ORDER BY m.order_no
    """)
    if not modules.empty:
        fig = px.bar(modules, x="module_name", y="progress", color="main_tool", range_y=[0, 100], title="Progress by Module")
        fig.update_layout(height=330, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,255,255,.65)")
        st.plotly_chart(fig, width="stretch")
    evals = table("SELECT color_score, typography_score, layout_score, alignment_score, spacing_score, creativity_score FROM evaluations")
    if evals.empty:
        evals = pd.DataFrame([DEMO_EVALUATION])
    score_df = pd.DataFrame({"Principle": [c.replace("_score", "").title() for c in evals.columns], "Score": evals.mean().values})
    fig2 = px.bar(score_df, x="Principle", y="Score", range_y=[0, 10], title="Scores by Design Principle", color="Score", color_continuous_scale=["#F7A8C4", "#C8B6FF", "#37B27D"])
    fig2.update_layout(height=330, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,255,255,.65)")
    st.plotly_chart(fig2, width="stretch")
    logs = table("SELECT log_date, SUM(minutes_spent) minutes FROM daily_logs GROUP BY log_date ORDER BY log_date")
    if logs.empty:
        logs = pd.DataFrame({"log_date": pd.date_range(end=datetime.now(), periods=len(DEMO_WEEKLY_MINUTES)).date, "minutes": DEMO_WEEKLY_MINUTES})
    fig3 = px.line(logs, x="log_date", y="minutes", markers=True, title="Weekly Practice Minutes")
    fig3.update_traces(line_color="#D9A441")
    fig3.update_layout(height=300, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,255,255,.65)")
    st.plotly_chart(fig3, width="stretch")


def home():
    student_name = setting("student_name", STUDENT_NAME)
    hero_banner(
        APP_COPY["home_title"].format(student_name=student_name),
        APP_COPY["home_subtitle"].format(student_name=student_name, developer_credit=DEVELOPER_CREDIT),
    )
    motivational_box(APP_COPY["motivation"])
    tasks_done = scalar("SELECT COUNT(*) FROM tasks WHERE status IN ('Evaluated','Improved','Added to Portfolio')")
    portfolio_count = scalar("SELECT COUNT(*) FROM portfolio_items")
    avg_score = scalar("SELECT COALESCE(ROUND(AVG(overall_score),1),0) FROM evaluations")
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: metric_card("Total Progress", f"{progress_percent()}%", "LC")
    with c2: metric_card("Tasks Completed", tasks_done, "OK")
    with c3: metric_card("Portfolio Items", portfolio_count, "PF")
    with c4: metric_card("Average Score", avg_score, "SC")
    with c5: metric_card("Current Streak", "Demo 3 days", "ST")
    next_task = table("SELECT task_title, task_description FROM tasks WHERE status='Not Started' ORDER BY due_date LIMIT 1")
    st.markdown("<div class='soft-card'><h3>Today's recommended task</h3>", unsafe_allow_html=True)
    st.write(next_task.iloc[0]["task_title"] if not next_task.empty else "Review and improve one portfolio item.")
    st.caption(APP_COPY["weekly_focus"])
    if st.button("Continue Learning"):
        st.session_state["quick_note"] = "Continue from Canva Studio."
        st.success("Go to the Canva Studio slide and complete the first output.")
    st.markdown("</div>", unsafe_allow_html=True)
    cols = st.columns(5)
    wins = ["Canva Confidence Win", "Design Eye Training", "Photopea Editing Skill", "Drawing Talent Growth", "Portfolio Readiness"]
    for col, title in zip(cols, wins):
        with col:
            st.markdown(f"<div class='mini-card'><strong>{title}</strong><p>One small focused win, one improvement, one saved result.</p></div>", unsafe_allow_html=True)
    charts()


def roadmap():
    hero_banner("Learning Roadmap", "One concept, one tool, one practical output, one evaluation, one improvement.")
    st.subheader("How the program connects each model to the real tool")
    for tool_name, connection in TOOL_CONNECTIONS.items():
        tool_connection_panel(tool_name, connection)
    for item in ROADMAP:
        module_card(f"{item['order']}. {item['focus']}", item["tool"], 18 if item["order"] == 1 else 0, item["objective"])
        st.write(f"Skills: {item['skills']}")
        st.write(f"First tasks: {item['tasks']}")
        if st.button(f"Start {item['focus']}", key=f"start_{item['order']}"):
            st.success("Module is ready. Pick the first task from the Task Board.")


def canva_studio():
    hero_banner("Canva Studio", "Start with fast beautiful results so confidence appears immediately.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "A Canva design is built from editable layers: background, shape, headline, support text, and export frame.",
            "Watch the built-in model: notice which element is biggest, where the eye goes first, and how color contrast keeps it readable.",
            "Use the controls below to edit text, move elements, resize, recolor, hide/show layers, and save the final result.",
        )
    with connect_col:
        tool_connection_panel("Canva", TOOL_CONNECTIONS["Canva"])
        tool_account_panel("Canva", TOOL_CONNECTIONS["Canva"])
    guided_studio(
        "Built-in Canva Model",
        "The studio gives the model, the structure, and the edit path. Follow it in order.",
        [
            "Study the model composition already shown on the canvas.",
            "Edit only the headline and supporting message.",
            "Check color contrast, text size, spacing, and alignment.",
            "Save the improved version to portfolio when the teacher path is complete.",
        ],
        "MOTIVATION POST",
        "A neon social post model with headline, support text, visual panels, hierarchy, and export-ready spacing.",
        "Canva-style model inside the app",
    )
    st.subheader("Canva-style editor inside the program")
    edit_cols = st.columns(4)
    headline = edit_cols[0].text_input("Headline text", "CREATE WITH COURAGE")
    support = edit_cols[1].text_input("Support text", "One clean idea, one strong layout, one finished post.")
    bg_color = edit_cols[2].color_picker("Background color", "#071126")
    accent_color = edit_cols[3].color_picker("Accent shape color", "#FF3EA8")
    layer_cols = st.columns(4)
    headline_color = layer_cols[0].color_picker("Headline color", "#FFFFFF")
    support_color = layer_cols[1].color_picker("Support color", "#CFE8FF")
    show_shape = layer_cols[2].toggle("Show shape layer", value=True)
    show_support = layer_cols[3].toggle("Show support layer", value=True)
    move_cols = st.columns(4)
    headline_x = move_cols[0].slider("Headline X", 0, 80, 9)
    headline_y = move_cols[1].slider("Headline Y", 0, 80, 22)
    headline_size = move_cols[2].slider("Headline size", 24, 88, 52)
    shape_size = move_cols[3].slider("Shape size", 40, 220, 120)
    move2_cols = st.columns(4)
    support_x = move2_cols[0].slider("Support X", 0, 80, 10)
    support_y = move2_cols[1].slider("Support Y", 0, 85, 55)
    support_size = move2_cols[2].slider("Support size", 14, 38, 22)
    shape_x = move2_cols[3].slider("Shape X", 0, 80, 68)
    shape_y = st.slider("Shape Y", 0, 80, 20)
    editable_canvas(
        "Layer editor",
        "Live model canvas",
        headline,
        support,
        bg_color,
        accent_color,
        headline_color,
        support_color,
        headline_x,
        headline_y,
        headline_size,
        support_x,
        support_y,
        support_size,
        shape_x,
        shape_y,
        shape_size,
        show_shape=show_shape,
        show_support=show_support,
    )
    for col, skill in zip(st.columns(3) * 2, CANVA_SKILLS):
        with col:
            st.markdown(f"<div class='mini-card'><strong>{skill[0]}</strong><p>{skill[1]}</p></div>", unsafe_allow_html=True)
    st.subheader("Template Study Worksheet")
    with st.form("canva_template"):
        fields = [field.format(student_name=setting("student_name", STUDENT_NAME)) for field in CANVA_WORKSHEET_FIELDS]
        answers = {f: st.text_area(f, height=70) for f in fields}
        submitted = st.form_submit_button("Save Worksheet")
    if submitted:
        st.success("Worksheet saved in this session. Now recreate the design from zero.")
    st.subheader("Recreate From Zero Workflow")
    for step in LEARNING_CYCLE:
        st.checkbox(step, key=f"cycle_canva_{step}")
    upload_and_quick_portfolio("Canva", "Instagram Posts")


def design_principles():
    hero_banner("Design Principles", "Learn why a design looks good before moving into Photopea, Photoshop, or AI.")
    lesson_block(
        "Every design principle answers one question: why does this layout look clear or messy?",
        "Watch each bad/good comparison and focus on one visible difference only.",
        "Recreate the good structure, then make one small original version.",
    )
    tabs = st.tabs(list(PRINCIPLES.keys()))
    for tab, (name, data) in zip(tabs, PRINCIPLES.items()):
        with tab:
            st.write(data["meaning"])
            principle_comparison_card(data["bad"], data["good"], data["reason"])
            st.info(f"Professional rule: {data['reason']}")
            st.write(f"Practice task: {data['task']}")
            guided_studio(
                name,
                "Teacher model: compare, recreate, then improve.",
                ["Read the bad example.", "Study the good example.", "Recreate the good structure inside the built-in canvas.", "Make one cleaner version."],
                name.upper(),
                data["task"],
                "Principle practice",
            )
            upload_and_quick_portfolio("Canva", name)


def photopea_lab():
    hero_banner("Photopea Lab", "Photopea is free, browser-based, and teaches the same core logic as Photoshop without overwhelming her.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "Photopea is layer logic: separate background, object, text, adjustment, and export.",
            "Watch the built-in before/after and identify what changed.",
            "Tick each layer skill, then name the exact correction before saving the practice.",
        )
    with connect_col:
        tool_connection_panel("Photopea", TOOL_CONNECTIONS["Photopea"])
        tool_account_panel("Photopea", TOOL_CONNECTIONS["Photopea"])
    guided_studio(
        "Photopea Layer Lab",
        "No external file needed. The teacher gives a built-in layered model.",
        [
            "Layer 1: neon background panel.",
            "Layer 2: image block and mask area.",
            "Layer 3: text overlay and glow effect.",
            "Layer 4: export frame and quality check.",
        ],
        "LAYER EDIT",
        "Practice layers, masks, adjustment thinking, and text-over-image composition inside the program.",
        "Layer model",
    )
    for item in PHOTOPEA_CHECKLIST:
        st.checkbox(item, key=f"photopea_{item}")
    st.subheader("Built-in Before / After Comparison")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='soft-card bad'><h4>Before</h4><p>Weak contrast, crowded text, unclear focus.</p></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='soft-card good'><h4>After</h4><p>Clear layer order, readable contrast, clean export frame.</p></div>", unsafe_allow_html=True)
    readiness_score = sum(st.session_state.get(f"photopea_{i}", False) for i in PHOTOPEA_CHECKLIST) / len(PHOTOPEA_CHECKLIST) * 100
    st.metric("Ready for Photoshop?", f"{readiness_score:.0f}%")
    upload_and_quick_portfolio("Photopea", "Photo Edits")


def ai_lab():
    hero_banner("AI Creative Lab", "AI is not a shortcut. AI is a creative assistant.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "A strong prompt is a design brief, not a random sentence.",
            "Watch how the formula adds subject, style, color, lighting, mood, composition, background, and quality.",
            "Build one final prompt and improve it before using any AI tool.",
        )
    with connect_col:
        tool_connection_panel("AI Creative Lab", TOOL_CONNECTIONS["AI Creative Lab"])
        tool_account_panel("AI Creative Lab", TOOL_CONNECTIONS["AI Creative Lab"])
    guided_studio(
        "AI Prompt Studio",
        "The program builds prompt discipline before generation.",
        [
            "Start with one subject.",
            "Add style, palette, lighting, mood, composition, and background.",
            "Remove copying language and keep the character original.",
            "Save the strong prompt as a portfolio planning asset.",
        ],
        "PROMPT ENGINE",
        "A structured AI idea board for backgrounds, character references, and brand moodboards.",
        "Original idea only",
    )
    st.markdown(f"<div class='soft-card'><strong>Prompt structure:</strong> {PROMPT_FORMULA}</div>", unsafe_allow_html=True)
    with st.form("prompt_builder"):
        cols = st.columns(4)
        subject = cols[0].text_input("Subject", "cute original student character")
        style = cols[1].text_input("Style", "soft cartoon")
        color = cols[2].text_input("Color", "navy and gold")
        mood = cols[3].text_input("Mood", "warm and brave")
        composition = st.text_input("Lighting, composition, background, quality", "warm lighting, clean background, expressive eyes, professional character design sheet")
        build = st.form_submit_button("Build Strong Prompt")
    if build:
        prompt = f"{subject}, {style} style, {color} color palette, {mood} mood, {composition}"
        st.code(prompt)
    weak = st.text_area("Weak prompt to improve", "make a nice poster")
    if st.button("Improve Prompt"):
        st.write(improve_prompt(weak))
    st.warning("AI ethics: do not copy artists directly, do not imitate stolen characters, and always create original references.")
    upload_and_quick_portfolio("AI Prompt", "AI Prompts")


def ibispaint_lab():
    hero_banner("ibisPaint Drawing Lab", f"This module turns {setting('student_name', STUDENT_NAME)}'s drawing talent into a professional advantage.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "Digital drawing becomes easier when every job has its own layer.",
            "Watch the sketch-to-line-to-color layer order.",
            "Follow the teacher challenge and improve one line, one shape, and one color area.",
        )
    with connect_col:
        tool_connection_panel("ibisPaint", TOOL_CONNECTIONS["ibisPaint"])
        tool_account_panel("ibisPaint", TOOL_CONNECTIONS["ibisPaint"])
    guided_studio(
        "ibisPaint Drawing Board",
        "The teacher gives the sketch order and the digital layer structure.",
        [
            "Sketch layer: simple shapes only.",
            "Line layer: stabilizer and clean contour.",
            "Color layer: flat colors before shadows.",
            "Export layer: transparent PNG asset.",
        ],
        "ICON SET",
        "Five simple neon icons built from circles, lines, and clean silhouettes.",
        "Drawing path locked",
    )
    for skill in IBISPAINT_SKILLS:
        st.checkbox(skill, key=f"ibis_{skill}")
    st.subheader("Daily Drawing Challenge")
    st.markdown(f"<div class='soft-card'><h4>Today's teacher challenge</h4><p>{DRAWING_CHALLENGES[0]} - finish this before moving to the next drawing model.</p></div>", unsafe_allow_html=True)
    st.text_area("Improvement notes", "What line, color, or shape will be improved next?")
    upload_and_quick_portfolio("ibisPaint", "Digital Drawings")


def illustration_workflow():
    hero_banner("Illustration Workflow", "Connect drawing, editing, and composition into one finished design.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "Illustration is a workflow: sketch, line, color, shadow, export, compose.",
            "Watch the built-in pipeline from icon asset to poster composition.",
            "Follow the steps in order and save the final illustrated composition.",
        )
    with connect_col:
        tool_connection_panel("Illustration Workflow", TOOL_CONNECTIONS["Illustration Workflow"])
        tool_account_panel("Illustration Workflow", TOOL_CONNECTIONS["Illustration Workflow"])
    guided_studio(
        "Illustration Pipeline",
        "The teacher leads the full flow from ibisPaint asset to Photopea composition.",
        [
            "Sketch a simple object or mascot.",
            "Create clean line art and flat color.",
            "Add one shadow direction only.",
            "Place the asset into a poster layout.",
            "Evaluate color, spacing, hierarchy, and export readiness.",
        ],
        "ILLUSTRATION FLOW",
        "A guided pipeline: drawing asset, transparent export, poster composition, final review.",
        "ibisPaint + Photopea",
    )
    upload_and_quick_portfolio("ibisPaint + Photopea", "Final Projects")


def photoshop_workflow():
    hero_banner("Photoshop Workflow", f"Photoshop is powerful but can be overwhelming. {setting('student_name', STUDENT_NAME)} starts it after Canva and Photopea.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "Photoshop comes later because the workflow matters more than memorizing every button.",
            "Watch the non-destructive edit model: smart object, mask, adjustment layer, export.",
            "Follow only the essential workflow and save the clean final version.",
        )
    with connect_col:
        tool_connection_panel("Photoshop", TOOL_CONNECTIONS["Photoshop"])
        tool_account_panel("Photoshop", TOOL_CONNECTIONS["Photoshop"])
    guided_studio(
        "Photoshop Workflow Model",
        "Only the useful workflow, not every Photoshop tool.",
        [
            "Smart object for the main artwork.",
            "Mask for clean composition edges.",
            "Adjustment layer for color correction.",
            "Export check for portfolio quality.",
        ],
        "SMART EDIT",
        "A non-destructive poster workflow model that follows Canva and Photopea logic.",
        "Professional workflow",
    )
    st.info("She does not need to master all Photoshop. She only needs the design workflow.")
    cols = st.columns(3)
    comparisons = [("Canva", "Fast layout and confidence"), ("Photopea", "Layer logic and editing bridge"), ("Photoshop", "Professional non-destructive workflow")]
    for col, (tool, value) in zip(cols, comparisons):
        with col:
            st.markdown(f"<div class='mini-card'><strong>{tool}</strong><p>{value}</p></div>", unsafe_allow_html=True)
    for item in PHOTOSHOP_SKILLS:
        st.checkbox(item, key=f"ps_{item}")
    upload_and_quick_portfolio("Photoshop", "Final Projects")


def character_design():
    hero_banner("Character Design Studio", "Character design is not just drawing. It is thinking.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "A character is built from choices: shape, silhouette, palette, expression, outfit, pose, and story.",
            "Watch the character sheet model and study how each panel explains personality.",
            "Complete the brief first, then draw or generate only original references.",
        )
    with connect_col:
        tool_connection_panel("Character Design", TOOL_CONNECTIONS["Character Design"])
        tool_account_panel("Character Design", TOOL_CONNECTIONS["Character Design"])
    guided_studio(
        "Character Sheet Model",
        "The program leads the character thinking before final drawing.",
        [
            "Use the shape language from the teacher brief.",
            "Build silhouette before details.",
            "Use color psychology for mood.",
            "Finish expression, outfit, pose, and backstory.",
        ],
        "BRAVE CHARACTER",
        "A character sheet model with pose, expressions, palette, outfit, and story panels.",
        "Character design path",
    )
    for col, area in zip(st.columns(4) + st.columns(3), CHARACTER_AREAS):
        with col:
            st.markdown(f"<div class='mini-card'><strong>{area}</strong><p>Make this choice clear and intentional.</p></div>", unsafe_allow_html=True)
    with st.form("character_brief"):
        style = st.text_input("Style", "soft cartoon")
        personality = st.text_input("Personality", "shy but brave")
        colors = COLOR_OPTIONS[:2]
        st.markdown(f"<div class='soft-card'><h4>Teacher palette</h4><p>{', '.join(colors)}. Use this fixed palette for the current character sheet.</p></div>", unsafe_allow_html=True)
        backstory = st.text_area("Backstory", "Why does this character exist?")
        go = st.form_submit_button("Generate Character Brief")
    if go:
        st.write(generate_character_idea(style, f"{personality}. Colors: {colors}. Backstory: {backstory}"))
    for task in ["Design a shy but brave character", "Create 3 expressions", "Create 3 outfit options", "Create a character color palette", "Create a final character sheet"]:
        st.checkbox(task, key=f"char_{task}")
    upload_and_quick_portfolio("ibisPaint + Leonardo AI", "Character Designs")


def advanced_ai_style():
    hero_banner("Advanced AI Style", "Explore style only after the design eye is trained.")
    explain_col, connect_col = st.columns([1.08, .92])
    with explain_col:
        lesson_block(
            "Advanced AI style is art direction: subject, style, mood, color, light, and composition must agree.",
            "Watch three style directions and compare which one best serves the project.",
            "Write one advanced prompt, then save only the strongest direction.",
        )
    with connect_col:
        tool_connection_panel("Advanced AI Style", TOOL_CONNECTIONS["Advanced AI Style"])
        tool_account_panel("Advanced AI Style", TOOL_CONNECTIONS["Advanced AI Style"])
    tabs = st.tabs(["Direction 1", "Direction 2", "Direction 3"])
    directions = [
        ("Neon Academy", "cyan and magenta glow, futuristic learning dashboard, clean digital panels"),
        ("Soft Character Sheet", "lavender light, expressive character poses, clean background, portfolio-ready layout"),
        ("Luxury Brand Moodboard", "navy, champagne gold, editorial spacing, premium product composition"),
    ]
    for tab, (name, description) in zip(tabs, directions):
        with tab:
            guided_studio(
                name,
                "Teacher style direction",
                [
                    "Keep the subject original.",
                    "Match color palette to mood.",
                    "Use lighting to guide the eye.",
                    "Reject messy or copied references.",
                    "Save the best style direction.",
                ],
                name.upper(),
                description,
                "Midjourney-ready direction",
            )
    prompt = st.text_area("Final advanced prompt", "original creative student character, futuristic neon academy style, cyan and magenta glow, clean digital panels, expressive eyes, portfolio-ready composition, high quality")
    if st.button("Save Advanced AI Style Prompt"):
        execute("""INSERT INTO portfolio_items(title,category,tool_used,description,file_path,score,feedback,improvement_notes,added_at)
            VALUES(?,?,?,?,?,?,?,?,?)""", ("Advanced AI Style Prompt", "AI Prompts", "Midjourney", prompt, "", 80, "Teacher-led advanced style direction.", "Test one variation at a time.", datetime.now().isoformat(timespec="seconds")))
        st.success("Advanced AI style prompt saved to portfolio.")


def weekly_plan():
    hero_banner("Weekly Plan", "A practical week built around output, not endless watching.")
    c1, c2, c3, c4 = st.columns(4)
    minutes = c1.number_input("Available minutes per day", 10, 240, int(setting("daily_minutes", str(DEFAULT_DAILY_MINUTES))))
    focus = "Canva"
    difficulty = WEEKLY_DIFFICULTY_OPTIONS[1]
    mood = MOOD_OPTIONS[1]
    c2.metric("Teacher focus", focus)
    c3.metric("Difficulty", difficulty)
    c4.metric("Energy mode", mood)
    for day, task in WEEKLY_PLAN:
        st.markdown(f"<div class='soft-card'><strong>{day}</strong><p>{task}</p></div>", unsafe_allow_html=True)
    if st.button("Generate Optional AI Weekly Plan"):
        st.write(generate_weekly_plan(difficulty, minutes))
    text = "\n".join(f"{d}: {t}" for d, t in WEEKLY_PLAN)
    st.download_button("Export Weekly Plan Text", text, "weekly_plan.txt")
    with st.form("daily_log"):
        log_minutes = st.number_input("Minutes spent today", 0, 300, 30)
        completed = st.number_input("Completed tasks", 0, 10, 1)
        notes = st.text_area("Notes", f"Focus: {focus}. Mood: {mood}.")
        if st.form_submit_button("Save Daily Log"):
            add_daily_log(focus, log_minutes, completed, mood, notes)
            st.success("Daily log saved.")


def task_board():
    hero_banner("Task Board", "Move every guided design from teacher model to evaluation, improvement, and portfolio.")
    tasks = table("SELECT t.*, m.main_tool, m.module_name FROM tasks t LEFT JOIN modules m ON m.id=t.module_id ORDER BY due_date")
    f1, f2, f3 = st.columns(3)
    tool = f1.selectbox("Filter by tool", ["All"] + sorted(tasks["main_tool"].dropna().unique().tolist()))
    status = f2.selectbox("Filter by status", ["All"] + TASK_STATUSES)
    difficulty = f3.selectbox("Filter by difficulty", TASK_DIFFICULTY_OPTIONS)
    filtered = tasks.copy()
    if tool != "All":
        filtered = filtered[filtered["main_tool"] == tool]
    if status != "All":
        filtered = filtered[filtered["status"] == status]
    statuses = TASK_STATUSES
    cols = st.columns(3)
    for idx, stat in enumerate(statuses):
        with cols[idx % 3]:
            st.markdown(f"<div class='taskcol'><h4>{stat}</h4>", unsafe_allow_html=True)
            for _, row in filtered[filtered["status"] == stat].head(8).iterrows():
                task_card(row.to_dict())
            st.markdown("</div>", unsafe_allow_html=True)
    st.subheader("Add or Update Task")
    with st.form("task_edit"):
        modules = table("SELECT id, module_name FROM modules ORDER BY order_no")
        module_label = st.selectbox("Module", modules["module_name"].tolist())
        title = st.text_input("Task title")
        desc = st.text_area("Task description")
        new_status = st.selectbox("Status", statuses)
        score = st.number_input("Score", 0, 100, 0)
        feedback = st.text_area("Feedback")
        if st.form_submit_button("Save Task"):
            module_id = int(modules[modules["module_name"] == module_label]["id"].iloc[0])
            execute("""INSERT INTO tasks(module_id,lesson_id,task_title,task_description,output_type,due_date,status,score,feedback,created_at,completed_at)
                    VALUES(?,?,?,?,?,?,?,?,?,?,?)""", (module_id, None, title, desc, "Design output", datetime.now().date().isoformat(), new_status, score or None, feedback, datetime.now().isoformat(timespec="seconds"), datetime.now().isoformat(timespec="seconds") if new_status != "Not Started" else None))
            st.success("Task saved.")
    st.download_button("Export Tasks CSV", tasks.to_csv(index=False), "tasks.csv")


def portfolio():
    hero_banner("Portfolio", "Collect the best versions, not every first draft.")
    items = table("SELECT * FROM portfolio_items ORDER BY added_at DESC")
    if items.empty:
        st.info(APP_COPY["portfolio_empty"])
    for _, item in items.iterrows():
        with st.container():
            c1, c2 = st.columns([1, 2])
            path = item.get("file_path")
            with c1:
                if path and Path(path).exists() and Path(path).suffix.lower() in [".png", ".jpg", ".jpeg"]:
                    st.image(path, width="stretch")
                else:
                    st.markdown("<div class='mini-card'><strong>No preview</strong><p>PDF or prompt item.</p></div>", unsafe_allow_html=True)
            with c2:
                st.markdown(f"<div class='soft-card'><h3>{item['title']} {score_badge(item['score'] or 0)}</h3><p>{item['category']} | {item['tool_used']}</p><p>{item['description']}</p><p><strong>Strengths:</strong> {item['feedback']}</p><p><strong>Improve:</strong> {item['improvement_notes']}</p></div>", unsafe_allow_html=True)
                if st.button("Mark as best work", key=f"best_{item['id']}"):
                    execute("UPDATE portfolio_items SET best_work=1 WHERE id=?", (int(item["id"]),))
                    st.success("Marked as best work.")
    st.download_button("Export Portfolio CSV", items.to_csv(index=False), "portfolio.csv")
    if st.button("Export Portfolio HTML Report"):
        out = write_portfolio_report()
        st.success(f"Report created: {out}")


def upload_evaluation():
    hero_banner("Teacher Evaluation", "The program evaluates the current guided work inside the studio.")
    guided_studio(
        "Evaluation Model",
        "Score the guided design after following the teacher path.",
        [
            "Check color and contrast.",
            "Check typography and hierarchy.",
            "Check layout, alignment, and spacing.",
            "Decide the next exact improvement.",
        ],
        "REVIEW MODE",
        "A built-in evaluation canvas for the current practice output.",
        "Teacher review",
    )
    title = st.text_input("Current guided design title", "Guided neon design")
    category = "Final Projects"
    tool = "Studio System"
    st.markdown(f"<div class='soft-card'><h4>Teacher classification</h4><p>Category: {category}<br>Tool focus: {tool}</p></div>", unsafe_allow_html=True)
    description = st.text_area("Teacher description", "Built inside the studio following the guided learning path.")
    scores = {key: st.slider(label, 1, 10, 7) for key, label in EVALUATION_LABELS.items()}
    overall = calculate_overall(scores) * 10
    decision, decision_text = readiness(overall)
    strengths, improvements, next_action = feedback_from_scores(scores)
    st.markdown(f"<div class='soft-card'><h3>Overall Score: {overall:.1f}</h3><p><strong>{decision}</strong> - {decision_text}</p><p>Strengths: {strengths}</p><p>Improve: {improvements}</p><p>Next action: {next_action}</p></div>", unsafe_allow_html=True)
    if st.button("Save Evaluation and Portfolio Item"):
        file_path = ""
        now = datetime.now().isoformat(timespec="seconds")
        with connect() as conn:
            cur = conn.execute("""INSERT INTO portfolio_items(title,category,tool_used,description,file_path,score,feedback,improvement_notes,added_at)
                VALUES(?,?,?,?,?,?,?,?,?)""", (title, category, tool, description, file_path, overall, strengths, improvements, now))
            item_id = cur.lastrowid
            conn.execute("""INSERT INTO evaluations(portfolio_item_id,color_score,typography_score,layout_score,alignment_score,spacing_score,creativity_score,hierarchy_score,overall_score,strengths,improvements,next_action,created_at)
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""", (item_id, scores["color_score"], scores["typography_score"], scores["layout_score"], scores["alignment_score"], scores["spacing_score"], scores["creativity_score"], scores["hierarchy_score"], overall, strengths, improvements, next_action, now))
            conn.commit()
        st.success("Saved. The work is now tracked in portfolio and evaluations.")
    evals = table("SELECT * FROM evaluations")
    st.download_button("Export Evaluation CSV", evals.to_csv(index=False), "evaluations.csv")


def ai_coach_page():
    hero_banner("AI Coach", "Kind, short, practical coaching that keeps the focus on making real work.")
    mode = st.selectbox("Coach mode", COACH_MODES)
    user_text = st.text_area("What should the coach help with?")
    if st.button("Ask Coach"):
        if mode == "Improve my prompt":
            st.write(improve_prompt(user_text))
        elif mode == "Create character idea":
            st.write(generate_character_idea("soft original", user_text))
        elif mode == "Create a weekly plan":
            st.write(generate_weekly_plan(setting("current_level", DEFAULT_LEVEL), setting("daily_minutes", str(DEFAULT_DAILY_MINUTES))))
        elif mode == "Give me feedback":
            st.write(generate_feedback(user_text, "User described scores manually."))
        else:
            st.write(fallback_response(f"{mode}: {user_text}"))


def analytics():
    hero_banner("Progress Analytics", "See what is growing, what needs practice, and what is ready for the portfolio.")
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Strongest skill", "Creativity")
    c2.metric("Weakest skill", "Alignment")
    c3.metric("Next practice", "Typography poster")
    c4.metric("Portfolio readiness", f"{progress_percent()}%")
    c5.metric("Consistency score", "72%")
    charts()
    evals = table("SELECT color_score, typography_score, layout_score, alignment_score, spacing_score, creativity_score FROM evaluations")
    if evals.empty:
        evals = pd.DataFrame([DEMO_EVALUATION])
    categories = [c.replace("_score", "").title() for c in evals.columns]
    values = evals.mean().tolist()
    fig = go.Figure(data=go.Scatterpolar(r=values + [values[0]], theta=categories + [categories[0]], fill="toself", line_color="#F7A8C4"))
    fig.update_layout(title="Strength and Weakness Radar", polar=dict(radialaxis=dict(visible=True, range=[0, 10])), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch")


def settings():
    hero_banner("Settings", "Locked learning settings. Only level and daily time can be changed.")
    with st.form("settings"):
        minutes = st.number_input("Daily available minutes", 10, 240, int(setting("daily_minutes", str(DEFAULT_DAILY_MINUTES))))
        current_level = setting("current_level", DEFAULT_LEVEL)
        current_level_index = LEVEL_OPTIONS.index(current_level) if current_level in LEVEL_OPTIONS else 0
        level = st.selectbox("Current level", LEVEL_OPTIONS, index=current_level_index)
        if st.form_submit_button("Save Settings"):
            for key, value in {"daily_minutes": minutes, "current_level": level}.items():
                set_setting(key, value)
            st.success("Settings saved.")
    provider = get_provider_config()
    chatgpt_status = "Locked and connected" if get_openai_key() else "Locked - OpenAI API key not configured"
    deepseek_status = "Configured as backup" if get_deepseek_key() else "Not configured"
    st.markdown(
        f"""
        <div class="soft-card">
          <span class="badge">AI connection lock</span>
          <h3>ChatGPT model</h3>
          <p><strong>Status:</strong> {chatgpt_status}</p>
          <p><strong>Active coach provider:</strong> {provider["provider"]}</p>
          <p><strong>DeepSeek backup:</strong> {deepseek_status}</p>
          <p>OpenAI API access is billed separately from ChatGPT subscriptions. No OpenAI key was created because it is not a free API account flow.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def upload_and_quick_portfolio(default_tool, default_category):
    with st.expander("Teacher-led save to portfolio"):
        title = st.text_input("Teacher design title", value=f"{default_tool} guided practice", key=f"title_{default_tool}_{default_category}")
        notes = st.text_area("Teacher improvement notes", value="Followed the built-in model and improved the weakest visual area.", key=f"notes_{default_tool}_{default_category}")
        score = st.slider("Teacher score", 1, 100, 75, key=f"score_{default_tool}_{default_category}")
        if st.button("Add to Portfolio", key=f"add_{default_tool}_{default_category}"):
            execute("""INSERT INTO portfolio_items(title,category,tool_used,description,file_path,score,feedback,improvement_notes,added_at)
                VALUES(?,?,?,?,?,?,?,?,?)""", (title or f"{default_tool} practice", default_category, default_tool, notes, "", score, "Teacher-led built-in practice.", notes, datetime.now().isoformat(timespec="seconds")))
            st.success("Added to portfolio.")


SLIDE_VIEWS = [
    home, roadmap, canva_studio, design_principles, photopea_lab, ai_lab,
    ibispaint_lab, illustration_workflow, photoshop_workflow, character_design, advanced_ai_style, weekly_plan,
    task_board, portfolio, upload_evaluation, ai_coach_page, analytics, settings, render_academy_page,
]
SLIDES = [{"title": title, "view": view} for title, view in zip(SLIDE_TITLES, SLIDE_VIEWS)]


def slide_nav(slides):
    if "slide_index" not in st.session_state:
        st.session_state.slide_index = 0

    max_index = len(slides) - 1
    st.session_state.slide_index = max(0, min(st.session_state.slide_index, max_index))
    active = st.session_state.slide_index
    progress = round(((active + 1) / len(slides)) * 100)

    st.markdown(
        f"""
        <div class="slide-shell">
          <div class="slide-title">{APP_NAME} - Slide {active + 1} of {len(slides)}: {slides[active]["title"]}</div>
          <div class="slide-progress"><div style="width:{progress}%"></div></div>
          <div class="slide-caption">Current learning space: {slides[active]["title"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    prev_col, next_col = st.columns([1, 1])
    with prev_col:
        if st.button("Previous Slide", disabled=active == 0, width="stretch"):
            st.session_state.slide_index -= 1
            st.rerun()
    with next_col:
        if st.button("Next Slide", disabled=active == max_index, width="stretch"):
            st.session_state.slide_index += 1
            st.rerun()

    for row_start in range(0, len(slides), 4):
        cols = st.columns(4)
        for offset, col in enumerate(cols):
            slide_index = row_start + offset
            if slide_index >= len(slides):
                continue
            title = slides[slide_index]["title"]
            label = f"{slide_index + 1}. {title}"
            if slide_index == active:
                label = f"Current: {label}"
            with col:
                if st.button(label, key=f"slide_btn_{slide_index}", width="stretch"):
                    st.session_state.slide_index = slide_index
                    st.rerun()

    return slides[st.session_state.slide_index]


current_slide = slide_nav(SLIDES)
current_slide["view"]()
