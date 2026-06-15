import base64
from pathlib import Path
import streamlit as st


def _asset_data_uri(name):
    path = Path(__file__).resolve().parents[1] / "assets" / name
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def inject_css():
    hero_image = _asset_data_uri("neon_reference.png")
    st.markdown(
        f"""
        <style>
        :root {{
          --void:#090B22;
          --space:#121633;
          --panel:#171D42;
          --panel-2:#202A5A;
          --ink:#F7FBFF;
          --muted:#AAB6E8;
          --line:rgba(117,241,255,.26);
          --cyan:#35F5FF;
          --blue:#4E7BFF;
          --pink:#FF3EA8;
          --violet:#8B5CFF;
          --lime:#45FF8F;
          --gold:#FFD36A;
          --danger:#FF5576;
          --shadow:0 24px 70px rgba(0,0,0,.42);
          --glow-cyan:0 0 28px rgba(53,245,255,.34);
          --glow-pink:0 0 30px rgba(255,62,168,.30);
        }}
        .stApp {{
          background:
            radial-gradient(circle at 18% 12%, rgba(255,62,168,.20), transparent 28%),
            radial-gradient(circle at 78% 20%, rgba(53,245,255,.18), transparent 30%),
            radial-gradient(circle at 50% 92%, rgba(69,255,143,.12), transparent 22%),
            linear-gradient(140deg, #080A1F 0%, #111538 46%, #07091C 100%);
          color: var(--ink);
          font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }}
        [data-testid="stSidebar"], [data-testid="collapsedControl"] {{ display: none !important; }}
        section[data-testid="stSidebar"] {{ width: 0 !important; min-width: 0 !important; }}
        div[data-testid="stAppViewContainer"] > .main {{ margin-left: 0 !important; }}
        header[data-testid="stHeader"] {{ background: transparent !important; height: 0 !important; }}
        .block-container {{ max-width: 1420px; padding-top: 3.25rem; padding-bottom: 4rem; }}
        h1,h2,h3,h4,p,li,label,span,div {{ letter-spacing: 0 !important; }}
        h1,h2,h3,h4 {{ color: var(--ink); }}
        p, li {{ color: var(--muted); line-height: 1.62; }}
        a {{ color: var(--cyan); }}
        .hero {{
          position: relative;
          min-height: 310px;
          padding: 34px 38px;
          border-radius: 20px;
          border: 1px solid rgba(117,241,255,.28);
          background:
            linear-gradient(90deg, rgba(9,11,34,.88) 0%, rgba(12,16,45,.72) 46%, rgba(12,16,45,.24) 100%),
            url("{hero_image}");
          background-size: cover;
          background-position: center;
          box-shadow: var(--shadow), var(--glow-cyan);
          overflow: hidden;
          margin: 18px 0 22px 0;
        }}
        .hero:before {{
          content:"";
          position:absolute;
          inset: 0;
          background:
            linear-gradient(90deg, rgba(53,245,255,.16), transparent 26%),
            radial-gradient(circle at 16% 30%, rgba(255,62,168,.28), transparent 16%);
          pointer-events:none;
        }}
        .hero h1, .hero p {{ position: relative; max-width: 720px; }}
        .hero h1 {{
          color: #FFFFFF;
          margin: 0 0 14px 0;
          font-size: 2.55rem;
          line-height: 1.03;
          font-weight: 950;
          text-shadow: 0 0 24px rgba(53,245,255,.36);
        }}
        .hero p {{
          color: #DDE8FF;
          margin: 0;
          font-size: 1.02rem;
          line-height: 1.74;
        }}
        .soft-card, .mini-card, .taskcol, div[data-testid="stMetric"] {{
          background: linear-gradient(145deg, rgba(23,29,66,.88), rgba(15,20,50,.82));
          border: 1px solid var(--line);
          border-radius: 16px;
          box-shadow: 0 20px 46px rgba(0,0,0,.28);
          backdrop-filter: blur(12px);
        }}
        .soft-card {{ padding: 22px; margin-bottom: 16px; }}
        .mini-card {{ padding: 18px; min-height: 142px; }}
        .soft-card h3, .soft-card h4, .mini-card strong {{ color: #FFFFFF; }}
        .soft-card p, .mini-card p, .mini-card small {{ color: var(--muted); }}
        div[data-testid="stMetric"] {{
          padding: 18px;
          min-height: 126px;
          border-top: 1px solid rgba(53,245,255,.44);
        }}
        div[data-testid="stMetric"] [data-testid="stMetricLabel"] p {{
          color: #94A7FF;
          font-size: .78rem;
          font-weight: 850;
        }}
        div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
          color: #FFFFFF;
          font-weight: 950;
          text-shadow: 0 0 18px rgba(53,245,255,.22);
        }}
        .badge {{
          display:inline-block;
          padding: 6px 11px;
          border-radius: 999px;
          background: rgba(53,245,255,.12);
          color: var(--cyan);
          border: 1px solid rgba(53,245,255,.36);
          font-weight: 900;
          font-size:.76rem;
          box-shadow: var(--glow-cyan);
        }}
        .status {{
          display:inline-block;
          padding:5px 11px;
          border-radius:999px;
          background: rgba(255,62,168,.12);
          color:#FFB5DE;
          border: 1px solid rgba(255,62,168,.32);
          font-size:.76rem;
          font-weight:900;
        }}
        .quote {{
          border-left: 4px solid var(--lime);
          padding: 17px 19px;
          background: linear-gradient(135deg, rgba(69,255,143,.10), rgba(53,245,255,.08));
          border-radius: 16px;
          color: #EAFDFF;
          border-top: 1px solid rgba(69,255,143,.24);
          border-right: 1px solid rgba(53,245,255,.20);
          border-bottom: 1px solid rgba(53,245,255,.20);
          box-shadow: 0 0 30px rgba(69,255,143,.12);
          line-height: 1.65;
        }}
        .comparison {{ display:grid; grid-template-columns:1fr 1fr; gap:16px; align-items: stretch; }}
        .bad {{ border-left:4px solid var(--danger); }}
        .good {{ border-left:4px solid var(--lime); }}
        .taskcol {{ padding: 14px; min-height: 250px; }}
        .taskcol h4 {{ margin: 2px 0 12px 0; font-size: .98rem; color: #FFFFFF; }}
        .portfolio-img {{ border-radius: 14px; max-height: 230px; object-fit: cover; width: 100%; border: 1px solid var(--line); }}
        .stButton>button, .stDownloadButton>button {{
          border-radius: 12px;
          border: 1px solid rgba(53,245,255,.32);
          background: linear-gradient(135deg, rgba(53,245,255,.20), rgba(139,92,255,.20));
          color: #F7FBFF;
          font-weight: 900;
          min-height: 44px;
          box-shadow: 0 0 22px rgba(53,245,255,.12);
          transition: all .16s ease;
        }}
        .stButton>button:hover, .stDownloadButton>button:hover {{
          border-color: rgba(255,62,168,.68);
          color: #FFFFFF;
          transform: translateY(-1px);
          box-shadow: var(--glow-pink);
        }}
        .stButton>button:disabled {{
          background: rgba(37,43,78,.55);
          color: #7F8BBE;
          border-color: rgba(127,139,190,.20);
          box-shadow: none;
        }}
        .slide-shell {{
          background: linear-gradient(145deg, rgba(23,29,66,.96), rgba(10,14,38,.94));
          border: 1px solid rgba(53,245,255,.32);
          border-radius: 18px;
          padding: 22px 22px 24px 22px;
          box-shadow: var(--shadow), var(--glow-cyan);
          margin: 10px 0 18px 0;
          min-height: 118px;
        }}
        .slide-title {{
          color: #FFFFFF;
          font-size: 1.05rem;
          line-height: 1.35;
          font-weight: 950;
          margin: 0 0 13px 0;
          text-shadow: 0 0 18px rgba(53,245,255,.32);
          white-space: normal;
        }}
        .slide-progress {{ height: 7px; border-radius: 999px; background: rgba(255,255,255,.10); overflow: hidden; margin: 10px 0 7px 0; }}
        .slide-progress > div {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg,var(--cyan),var(--pink),var(--lime)); box-shadow: var(--glow-cyan); }}
        .slide-caption {{ color: var(--muted); font-size: .82rem; font-weight: 700; }}
        .studio-grid {{
          display:grid;
          grid-template-columns: 1.1fr .9fr;
          gap: 18px;
          align-items: stretch;
          margin: 16px 0;
        }}
        .design-canvas {{
          position: relative;
          min-height: 420px;
          border-radius: 20px;
          overflow: hidden;
          border: 1px solid rgba(53,245,255,.36);
          background:
            radial-gradient(circle at 22% 18%, rgba(255,62,168,.50), transparent 20%),
            radial-gradient(circle at 78% 22%, rgba(53,245,255,.48), transparent 22%),
            linear-gradient(135deg, #101846, #071126 72%);
          box-shadow: var(--shadow), var(--glow-cyan);
        }}
        .canvas-panel {{
          position:absolute;
          border:1px solid rgba(53,245,255,.42);
          background:rgba(13,18,46,.72);
          border-radius:14px;
          box-shadow: 0 0 24px rgba(53,245,255,.14);
        }}
        .canvas-panel.one {{ left:32px; top:34px; width:220px; height:110px; }}
        .canvas-panel.two {{ right:34px; top:52px; width:250px; height:150px; }}
        .canvas-panel.three {{ left:54px; bottom:42px; width:310px; height:92px; }}
        .canvas-title {{
          position:absolute;
          left:44px;
          top:170px;
          right:44px;
          color:#FFFFFF;
          font-size:2.55rem;
          line-height:1.02;
          font-weight:950;
          text-shadow:0 0 28px rgba(53,245,255,.55);
        }}
        .canvas-subtitle {{
          position:absolute;
          left:48px;
          top:280px;
          max-width:480px;
          color:#CFE8FF;
          font-size:1.02rem;
          line-height:1.55;
        }}
        .canvas-pill {{
          position:absolute;
          right:44px;
          bottom:46px;
          padding:10px 16px;
          border-radius:999px;
          border:1px solid rgba(69,255,143,.48);
          color:#D9FFE8;
          background:rgba(69,255,143,.12);
          font-weight:900;
        }}
        .teacher-steps {{
          display:grid;
          gap:10px;
        }}
        .teacher-step {{
          padding:13px 14px;
          border-radius:14px;
          border:1px solid rgba(117,241,255,.22);
          background:rgba(255,255,255,.045);
          color:#DDE8FF;
          font-weight:750;
        }}
        .lesson-block {{
          display:grid;
          grid-template-columns: .75fr 1fr 1fr;
          gap: 14px;
          margin: 14px 0 18px 0;
        }}
        .lesson-chip {{
          border-radius: 16px;
          border:1px solid rgba(117,241,255,.24);
          background: linear-gradient(145deg, rgba(23,29,66,.82), rgba(10,14,38,.78));
          padding: 16px;
          min-height: 128px;
        }}
        .lesson-chip strong {{
          display:block;
          color:#FFFFFF;
          margin-bottom: 8px;
          font-size: .95rem;
        }}
        .lesson-chip p {{ margin: 0; color: var(--muted); }}
        .editor-grid {{
          display:grid;
          grid-template-columns: 360px 1fr;
          gap: 18px;
          align-items: start;
          margin: 16px 0 20px 0;
        }}
        .editor-panel {{
          border-radius: 18px;
          border:1px solid rgba(117,241,255,.26);
          background: linear-gradient(145deg, rgba(23,29,66,.92), rgba(10,14,38,.90));
          box-shadow: var(--shadow);
          padding: 18px;
        }}
        .editor-canvas {{
          position:relative;
          height: 520px;
          border-radius: 22px;
          overflow:hidden;
          border:1px solid rgba(53,245,255,.38);
          background:
            radial-gradient(circle at 18% 18%, rgba(255,62,168,.42), transparent 22%),
            radial-gradient(circle at 76% 30%, rgba(53,245,255,.34), transparent 28%),
            linear-gradient(135deg, #0B1234, #06091C);
          box-shadow: var(--shadow), var(--glow-cyan);
        }}
        .edit-layer {{
          position:absolute;
          border-radius: 14px;
          outline: 1px dashed rgba(255,255,255,.32);
          outline-offset: 5px;
        }}
        .edit-text {{
          position:absolute;
          font-weight:950;
          line-height:1.02;
          text-shadow:0 0 24px rgba(53,245,255,.40);
          max-width: 90%;
          word-break: break-word;
        }}
        .edit-subtext {{
          position:absolute;
          font-weight:750;
          line-height:1.45;
          max-width: 80%;
          word-break: break-word;
        }}
        .layer-row {{
          display:flex;
          justify-content:space-between;
          align-items:center;
          gap:10px;
          border-radius: 12px;
          border:1px solid rgba(117,241,255,.18);
          padding:10px 12px;
          margin-bottom:8px;
          color:#DDE8FF;
          background:rgba(255,255,255,.04);
          font-weight:800;
        }}
        .tool-account-card {{
          position: sticky;
          top: 24px;
          border-radius: 20px;
          border: 1px solid rgba(53,245,255,.34);
          background:
            radial-gradient(circle at 80% 0%, rgba(255,62,168,.18), transparent 30%),
            linear-gradient(145deg, rgba(23,29,66,.94), rgba(8,12,34,.92));
          box-shadow: var(--shadow), var(--glow-cyan);
          padding: 20px;
          margin-bottom: 16px;
        }}
        .tool-account-card h3 {{
          color:#FFFFFF;
          margin: 8px 0 10px 0;
        }}
        .tool-account-step {{
          display:grid;
          grid-template-columns: 34px 1fr;
          gap:10px;
          align-items:start;
          padding: 11px 0;
          border-bottom: 1px solid rgba(117,241,255,.16);
        }}
        .tool-account-step:last-child {{ border-bottom: 0; }}
        .tool-account-step b {{
          display:inline-grid;
          place-items:center;
          width: 28px;
          height: 28px;
          border-radius: 50%;
          background: rgba(53,245,255,.14);
          color: var(--cyan);
          border: 1px solid rgba(53,245,255,.38);
        }}
        .tool-account-step span {{
          color:#DDE8FF;
          font-weight:800;
        }}
        .tool-account-step small {{
          display:block;
          color:var(--muted);
          margin-top: 4px;
          line-height:1.45;
        }}
        .stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox [data-baseweb="select"] {{
          border-radius: 12px !important;
          border-color: rgba(117,241,255,.28) !important;
          background-color: rgba(11,16,42,.86) !important;
          color: #FFFFFF !important;
        }}
        .stTabs [data-baseweb="tab-list"] {{ gap: 8px; border-bottom: 1px solid rgba(117,241,255,.24); }}
        .stTabs [data-baseweb="tab"] {{
          border-radius: 12px 12px 0 0;
          padding: 10px 16px;
          color: var(--muted);
          font-weight: 900;
        }}
        .stTabs [aria-selected="true"] {{
          color: #FFFFFF;
          background: rgba(53,245,255,.10);
          border: 1px solid rgba(53,245,255,.26);
          border-bottom: 0;
        }}
        .stProgress > div > div > div > div {{ background: linear-gradient(90deg,var(--cyan),var(--pink)) !important; }}
        @media (max-width: 900px) {{
          .studio-grid {{ grid-template-columns: 1fr; }}
          .editor-grid {{ grid-template-columns: 1fr; }}
          .lesson-block {{ grid-template-columns: 1fr; }}
        }}
        @media (max-width: 700px) {{
          .block-container {{ padding-left: 1rem; padding-right: 1rem; }}
          .comparison {{ grid-template-columns: 1fr; }}
          .hero {{ padding: 24px 22px; min-height: 300px; }}
          .hero h1 {{ font-size: 1.75rem; }}
          .mini-card {{ min-height: auto; }}
          .canvas-title {{ font-size:1.8rem; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero_banner(title, subtitle):
    st.markdown(f"<section class='hero'><h1>{title}</h1><p>{subtitle}</p></section>", unsafe_allow_html=True)


def metric_card(label, value, icon=""):
    st.metric(f"{icon} {label}".strip(), value)


def module_card(name, tool, progress, description):
    st.markdown(
        f"<div class='soft-card'><span class='badge'>{tool}</span><h3>{name}</h3><p>{description}</p><div class='status'>{progress}% complete</div></div>",
        unsafe_allow_html=True,
    )
    st.progress(int(progress))


def task_card(task):
    st.markdown(
        f"<div class='mini-card'><strong>{task.get('task_title','Task')}</strong><br><small>{task.get('status','')}</small><p>{task.get('task_description','')}</p><span class='status'>Score: {task.get('score') if task.get('score') is not None else 'Not scored'}</span></div>",
        unsafe_allow_html=True,
    )


def principle_comparison_card(bad, good, reason):
    st.markdown(
        f"<div class='comparison'><div class='soft-card bad'><h4>Bad example</h4><p>{bad}</p></div><div class='soft-card good'><h4>Good example</h4><p>{good}</p><p><strong>Why:</strong> {reason}</p></div></div>",
        unsafe_allow_html=True,
    )


def score_badge(score):
    color = "#45FF8F" if score >= 85 else "#FFD36A" if score >= 70 else "#FF5576"
    text = "#06111E" if score >= 70 else "#FFFFFF"
    return f"<span style='background:{color};color:{text};border-radius:999px;padding:6px 12px;font-weight:900'>{score}</span>"


def motivational_box(text):
    st.markdown(f"<div class='quote'>{text}</div>", unsafe_allow_html=True)


def tool_connection_panel(tool_name, connection):
    steps_html = "".join(f"<div class='teacher-step'>{idx}. {step}</div>" for idx, step in enumerate(connection["steps"], 1))
    st.markdown(
        f"""
        <div class="soft-card">
          <span class="badge">{tool_name} connection</span>
          <h3>{connection["model"]}</h3>
          <p><strong>Inside this program:</strong> {connection["inside_program"]}</p>
          <p><strong>When using the real tool:</strong> {connection["real_tool"]}</p>
          <div class="teacher-steps">{steps_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def tool_account_panel(tool_name, connection):
    from modules.database import setting, set_setting

    slug = "".join(ch.lower() if ch.isalnum() else "_" for ch in tool_name).strip("_")
    account_key = f"tool_account_{slug}"
    signed_key = f"tool_signed_{slug}"
    next_key = f"tool_next_{slug}"
    account_created = setting(account_key, "No") == "Yes"
    browser_signed = setting(signed_key, "No") == "Yes"
    next_action = setting(next_key, connection["steps"][0])
    status = "Ready" if account_created and browser_signed else "Setup needed"
    status_color = "#45FF8F" if status == "Ready" else "#FFD36A"

    st.markdown(
        f"""
        <div class="tool-account-card">
          <span class="badge">Real {tool_name}</span>
          <h3>{connection.get("account_label", "Connect real tool")}</h3>
          <p>{connection.get("signin_note", "Open the real tool in the browser and keep that browser profile signed in.")}</p>
          <div class="tool-account-step"><b>1</b><div><span>Create or open account</span><small>Use the official tool page. This app stores only learning status, never passwords.</small></div></div>
          <div class="tool-account-step"><b>2</b><div><span>Keep signed in through the browser</span><small>After sign-in, do not clear browser cookies for Leila's profile.</small></div></div>
          <div class="tool-account-step"><b>3</b><div><span>Return here and follow the teacher step</span><small>{next_action}</small></div></div>
          <p><strong>Status:</strong> <span style="color:{status_color};font-weight:950">{status}</span></p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        st.link_button("Create Account", connection.get("signup_url", connection.get("launch_url", "#")), width="stretch")
    with c2:
        st.link_button("Open Tool", connection.get("launch_url", connection.get("signup_url", "#")), width="stretch")
    with st.form(f"account_form_{slug}"):
        created = st.checkbox("Account created for Leila", value=account_created)
        signed = st.checkbox("Browser keeps this tool signed in", value=browser_signed)
        selected_next = st.selectbox("Teacher next step", connection["steps"], index=connection["steps"].index(next_action) if next_action in connection["steps"] else 0)
        if st.form_submit_button("Lock Tool Setup", width="stretch"):
            set_setting(account_key, "Yes" if created else "No")
            set_setting(signed_key, "Yes" if signed else "No")
            set_setting(next_key, selected_next)
            st.success(f"{tool_name} setup saved.")


def lesson_block(explain, watch, do):
    st.markdown(
        f"""
        <div class="lesson-block">
          <div class="lesson-chip"><strong>20% Explain</strong><p>{explain}</p></div>
          <div class="lesson-chip"><strong>20% Watch The Model</strong><p>{watch}</p></div>
          <div class="lesson-chip"><strong>60% Do It</strong><p>{do}</p></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def editable_canvas(title, subtitle, headline, support, bg_color, accent_color, headline_color, support_color, headline_x, headline_y, headline_size, support_x, support_y, support_size, shape_x, shape_y, shape_size, show_shape=True, show_support=True):
    shape_html = ""
    if show_shape:
        shape_html = f"<div class='edit-layer' style='left:{shape_x}%;top:{shape_y}%;width:{shape_size}px;height:{shape_size}px;border-radius:50%;background:{accent_color};box-shadow:0 0 34px {accent_color};'></div>"
    support_html = ""
    if show_support:
        support_html = f"<div class='edit-subtext' style='left:{support_x}%;top:{support_y}%;font-size:{support_size}px;color:{support_color};'>{support}</div>"
    st.markdown(
        f"""
        <div class="editor-grid">
          <div class="editor-panel">
            <span class="badge">{title}</span>
            <h3>{subtitle}</h3>
            <div class="layer-row"><span>Layer 1</span><span>Background</span></div>
            <div class="layer-row"><span>Layer 2</span><span>Neon shape</span></div>
            <div class="layer-row"><span>Layer 3</span><span>Headline text</span></div>
            <div class="layer-row"><span>Layer 4</span><span>Support text</span></div>
            <p>Use the controls above the live canvas. This is the same thinking as Canva: edit text, change color, move layers, resize elements, then evaluate.</p>
          </div>
          <div class="editor-canvas" style="background: radial-gradient(circle at 18% 18%, rgba(255,62,168,.42), transparent 22%), radial-gradient(circle at 76% 30%, rgba(53,245,255,.34), transparent 28%), {bg_color};">
            {shape_html}
            <div class="edit-text" style="left:{headline_x}%;top:{headline_y}%;font-size:{headline_size}px;color:{headline_color};">{headline}</div>
            {support_html}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def guided_studio(title, subtitle, steps, canvas_title, canvas_subtitle, pill="Teacher locked path"):
    steps_html = "".join(f"<div class='teacher-step'>{idx}. {step}</div>" for idx, step in enumerate(steps, 1))
    st.markdown(
        f"""
        <div class="studio-grid">
          <div class="design-canvas">
            <div class="canvas-panel one"></div>
            <div class="canvas-panel two"></div>
            <div class="canvas-panel three"></div>
            <div class="canvas-title">{canvas_title}</div>
            <div class="canvas-subtitle">{canvas_subtitle}</div>
            <div class="canvas-pill">{pill}</div>
          </div>
          <div class="soft-card">
            <span class="badge">{title}</span>
            <h3>{subtitle}</h3>
            <div class="teacher-steps">{steps_html}</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
