from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

from creative_design_academy.components.visual_blocks import VISUAL_DIR, ensure_visuals


OUTPUT_DIR = Path(__file__).resolve().parents[2] / "outputs"


def _set_styles(document):
    styles = document.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(10.5)
    for name in ["Heading 1", "Heading 2", "Heading 3"]:
        styles[name].font.name = "Aptos Display"
        styles[name].font.color.rgb = RGBColor(37, 99, 235)


def _add_cover(document, module):
    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("Creative Design Academy")
    run.bold = True
    run.font.size = Pt(28)
    run.font.color.rgb = RGBColor(15, 23, 42)
    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_run = subtitle.add_run(f"Module {module['id']}: {module['title']}")
    sub_run.bold = True
    sub_run.font.size = Pt(22)
    sub_run.font.color.rgb = RGBColor(37, 99, 235)
    tools = document.add_paragraph()
    tools.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tools.add_run("Core Tools: " + ", ".join(module["core_tools"])).italic = True
    document.add_paragraph()
    document.add_paragraph("Professional beginner track with step-by-step tutorials, visual explanations, practice projects, prompt banks, video resources, and course links.")
    document.add_page_break()


def _add_bullets(document, title, items):
    document.add_heading(title, level=2)
    for item in items:
        document.add_paragraph(item, style="List Bullet")


def _add_numbered(document, title, items):
    document.add_heading(title, level=2)
    for item in items:
        document.add_paragraph(item, style="List Number")


def _add_table(document, title, rows):
    document.add_heading(title, level=2)
    table = document.add_table(rows=1, cols=2)
    table.style = "Light Shading Accent 1"
    header = table.rows[0].cells
    header[0].text = "Item"
    header[1].text = "Link / Detail"
    for left, right in rows:
        cells = table.add_row().cells
        cells[0].text = str(left)
        cells[1].text = str(right)


def export_module_docx(module):
    ensure_visuals()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    document = Document()
    _set_styles(document)
    _add_cover(document, module)

    _add_bullets(document, "Learning Objectives", module["objectives"])
    _add_bullets(document, "Skill Roadmap", module["skills"])
    _add_numbered(document, "Step-by-Step Beginner Tutorial", module["tutorial_steps"])
    _add_bullets(document, "Detailed Feature Explanations", module["feature_explanations"])

    document.add_heading("Visual Explanation Block", level=2)
    visual_path = VISUAL_DIR / module["visual"]
    if visual_path.exists():
        document.add_picture(str(visual_path), width=Inches(6.4))

    document.add_heading("Practice Project", level=2)
    document.add_paragraph(module["practice_project"])
    _add_bullets(document, "Common Mistakes", module["common_mistakes"])
    _add_bullets(document, "Professional Upgrade Checklist", module["pro_tips"])
    _add_bullets(document, "AI Prompt / Workflow Bank", module["prompt_bank"])
    _add_table(document, "Video Resources", module["videos"])
    _add_table(document, "Course Links", list(module["courses"].items()))

    if module.get("portfolio_roadmap"):
        _add_bullets(document, "Final Portfolio Roadmap", module["portfolio_roadmap"])

    document.add_paragraph("Note: course availability, free access, and video availability may change by country, provider, account, or platform policy.")
    path = OUTPUT_DIR / f"Module_{module['id']:02d}_{module['title'].replace('&', 'and').replace(' ', '_').replace('/', '_')}.docx"
    document.save(path)
    return path


def export_master_index(modules):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    document = Document()
    _set_styles(document)
    _add_cover(document, {"id": "Master", "title": "10 Module Professional Track", "core_tools": ["Canva", "Photopea", "AI Image Tools", "ibisPaint", "Photoshop", "Midjourney"]})
    document.add_heading("Module Index", level=1)
    rows = [(f"Module {m['id']}: {m['title']}", "Core tools: " + ", ".join(m["core_tools"])) for m in modules]
    _add_table(document, "Complete Track", rows)
    document.add_heading("Portfolio Roadmap After Module 10", level=2)
    for item in modules[-1].get("portfolio_roadmap", []):
        document.add_paragraph(item, style="List Bullet")
    path = OUTPUT_DIR / "Creative_Design_Academy_Master_Index.docx"
    document.save(path)
    return path

