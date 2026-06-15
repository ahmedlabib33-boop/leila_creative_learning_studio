from pathlib import Path
from datetime import datetime
import pandas as pd
from .database import table, ROOT
from .app_config import APP_NAME


def portfolio_html_report(items: pd.DataFrame):
    rows = []
    for _, item in items.iterrows():
        rows.append(
            f"""
            <article class="card">
              <h2>{item.get('title','Untitled')}</h2>
              <p class="meta">{item.get('category','')} | {item.get('tool_used','')} | Score: {item.get('score','')}</p>
              <p>{item.get('description','')}</p>
              <p><strong>Feedback:</strong> {item.get('feedback','')}</p>
              <p><strong>Improve:</strong> {item.get('improvement_notes','')}</p>
            </article>
            """
        )
    return f"""
    <!doctype html>
    <html>
    <head>
      <meta charset="utf-8">
      <title>{APP_NAME} Portfolio</title>
      <style>
        body {{ font-family: Inter, Arial, sans-serif; margin: 0; background: #FFF3F8; color: #1F2A44; }}
        header {{ padding: 44px; background: linear-gradient(135deg,#F7A8C4,#C8B6FF); color: white; }}
        h1 {{ margin: 0; font-size: 38px; }}
        main {{ padding: 28px; display: grid; gap: 18px; }}
        .card {{ background: white; border-radius: 18px; padding: 22px; box-shadow: 0 18px 45px rgba(31,42,68,.10); border: 1px solid rgba(200,182,255,.45); }}
        .meta {{ color: #7B6688; }}
      </style>
    </head>
    <body>
      <header><h1>{APP_NAME}</h1><p>Portfolio report generated {datetime.now().strftime('%Y-%m-%d %H:%M')}</p></header>
      <main>{''.join(rows) if rows else '<p>No portfolio items yet.</p>'}</main>
    </body>
    </html>
    """


def write_portfolio_report():
    items = table("SELECT * FROM portfolio_items ORDER BY added_at DESC")
    html = portfolio_html_report(items)
    out = ROOT / "exports" / "reports" / f"portfolio_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out
