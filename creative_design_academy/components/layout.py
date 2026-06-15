import streamlit as st


def inject_academy_css():
    st.markdown(
        """
        <style>
        :root {
          --academy-bg:#07111f;
          --academy-panel:#0e1b2f;
          --academy-panel-2:#13243c;
          --academy-card:#f8fafc;
          --academy-ink:#f8fbff;
          --academy-muted:#9fb2d1;
          --academy-blue:#38bdf8;
          --academy-blue-2:#2563eb;
          --academy-line:rgba(148,163,184,.25);
          --academy-soft:#e8f3ff;
        }
        .academy-shell {
          border:1px solid rgba(56,189,248,.34);
          border-radius:22px;
          background:
            radial-gradient(circle at 18% 10%, rgba(56,189,248,.22), transparent 28%),
            radial-gradient(circle at 82% 0%, rgba(37,99,235,.22), transparent 24%),
            linear-gradient(135deg,#07111f 0%,#0d1a2e 54%,#07111f 100%);
          padding:26px;
          box-shadow:0 26px 80px rgba(0,0,0,.38);
          margin-top:18px;
        }
        .academy-hero {
          display:grid;
          grid-template-columns: 1.2fr .8fr;
          gap:24px;
          align-items:center;
          padding:34px;
          border-radius:22px;
          border:1px solid rgba(56,189,248,.28);
          background:linear-gradient(135deg,rgba(15,23,42,.90),rgba(14,27,47,.76));
          overflow:hidden;
        }
        .academy-hero h2 {
          color:#ffffff;
          font-size:2.25rem;
          line-height:1.04;
          margin:0 0 12px;
          font-weight:950;
        }
        .academy-hero p { color:#c9d8ef; font-size:1.02rem; margin:0; }
        .academy-orbit {
          min-height:230px;
          border-radius:22px;
          border:1px solid rgba(56,189,248,.34);
          background:
            radial-gradient(circle at 30% 28%, rgba(56,189,248,.76), transparent 11%),
            radial-gradient(circle at 72% 38%, rgba(37,99,235,.72), transparent 13%),
            radial-gradient(circle at 48% 68%, rgba(248,250,252,.28), transparent 9%),
            linear-gradient(140deg,rgba(15,23,42,.6),rgba(56,189,248,.10));
          box-shadow:0 0 46px rgba(56,189,248,.18) inset;
        }
        .academy-grid { display:grid; grid-template-columns: 250px 1fr; gap:22px; align-items:start; margin-top:22px; }
        .academy-sidebar {
          position:sticky;
          top:18px;
          border-radius:18px;
          padding:14px;
          background:linear-gradient(180deg,rgba(15,23,42,.94),rgba(14,27,47,.86));
          border:1px solid rgba(148,163,184,.22);
        }
        .academy-sidebar-title {
          color:#ffffff;
          font-weight:950;
          margin:4px 6px 12px;
          font-size:.92rem;
        }
        .academy-content {
          min-width:0;
        }
        .academy-card-dark, .academy-card-light {
          border-radius:18px;
          padding:20px;
          margin-bottom:16px;
          border:1px solid rgba(148,163,184,.22);
          box-shadow:0 18px 48px rgba(0,0,0,.24);
        }
        .academy-card-dark {
          background:linear-gradient(145deg,rgba(15,23,42,.92),rgba(14,27,47,.82));
        }
        .academy-card-light {
          background:linear-gradient(145deg,#ffffff,#eef7ff);
          color:#0f172a;
        }
        .academy-card-light p, .academy-card-light li { color:#334155; }
        .academy-kpi {
          border-radius:16px;
          padding:18px;
          background:linear-gradient(145deg,rgba(56,189,248,.16),rgba(37,99,235,.10));
          border:1px solid rgba(56,189,248,.28);
          min-height:118px;
        }
        .academy-kpi strong { display:block; color:#ffffff; font-size:1.8rem; }
        .academy-kpi span { color:#bdd7f7; font-weight:800; }
        .academy-module-card {
          height:100%;
          border-radius:18px;
          padding:18px;
          background:linear-gradient(145deg,rgba(248,250,252,.98),rgba(232,243,255,.96));
          border:1px solid rgba(56,189,248,.22);
          color:#0f172a;
        }
        .academy-module-card h4 { color:#0f172a; margin:8px 0; }
        .academy-module-card p { color:#475569; }
        .academy-pill {
          display:inline-block;
          border-radius:999px;
          padding:6px 10px;
          background:#dbeafe;
          color:#1d4ed8;
          font-size:.76rem;
          font-weight:950;
          margin:2px 4px 2px 0;
        }
        .academy-step {
          display:grid;
          grid-template-columns:42px 1fr;
          gap:12px;
          align-items:start;
          padding:14px;
          border-radius:16px;
          border:1px solid rgba(148,163,184,.24);
          background:rgba(255,255,255,.055);
          margin-bottom:10px;
        }
        .academy-step b {
          display:grid;
          place-items:center;
          width:34px;
          height:34px;
          border-radius:12px;
          background:#38bdf8;
          color:#07111f;
        }
        .academy-warning {
          border-left:4px solid #f59e0b;
          background:rgba(245,158,11,.10);
          padding:14px 16px;
          border-radius:14px;
          color:#fde68a;
          margin:10px 0;
        }
        .academy-visual {
          width:100%;
          border-radius:18px;
          border:1px solid rgba(56,189,248,.24);
          box-shadow:0 18px 48px rgba(0,0,0,.22);
        }
        @media(max-width: 980px) {
          .academy-grid, .academy-hero { grid-template-columns:1fr; }
          .academy-sidebar { position:relative; top:0; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def academy_hero():
    st.markdown(
        """
        <div class="academy-shell">
          <div class="academy-hero">
            <div>
              <h2>Creative Design Academy — 10 Module Professional Track</h2>
              <p>A structured beginner-to-portfolio learning system for Canva, design principles, Photopea, AI image generation, ibisPaint, illustration, character design, advanced editing, Midjourney consistency, and portfolio presentation.</p>
            </div>
            <div class="academy-orbit"></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_card(title, body="", light=False):
    class_name = "academy-card-light" if light else "academy-card-dark"
    st.markdown(f"<div class='{class_name}'><h3>{title}</h3>{body}</div>", unsafe_allow_html=True)

