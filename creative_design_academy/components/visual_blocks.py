from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import streamlit as st


VISUAL_DIR = Path(__file__).resolve().parents[1] / "assets" / "generated_visuals"


def _font(size=26):
    candidates = [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def _draw_card(draw, xy, label, fill, outline="#38BDF8"):
    draw.rounded_rectangle(xy, radius=22, fill=fill, outline=outline, width=3)
    x1, y1, x2, y2 = xy
    draw.text((x1 + 22, y1 + 20), label, font=_font(24), fill="#F8FBFF")


def make_diagram(filename, title, labels):
    VISUAL_DIR.mkdir(parents=True, exist_ok=True)
    path = VISUAL_DIR / filename
    if path.exists():
        return path
    img = Image.new("RGB", (1200, 720), "#07111F")
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, 1200, 720), fill="#07111F")
    draw.ellipse((-180, -160, 420, 360), fill="#123B63")
    draw.ellipse((820, -140, 1320, 360), fill="#1E3A8A")
    draw.text((54, 40), title, font=_font(46), fill="#FFFFFF")
    draw.text((58, 102), "Visual explanation block for beginner practice", font=_font(23), fill="#BBD4F6")
    positions = [
        (70, 180, 360, 300),
        (455, 180, 745, 300),
        (840, 180, 1130, 300),
        (70, 395, 360, 515),
        (455, 395, 745, 515),
        (840, 395, 1130, 515),
    ]
    fills = ["#0F2742", "#12395D", "#164A72", "#10243C", "#183E67", "#0B3351"]
    for idx, label in enumerate(labels[:6]):
        _draw_card(draw, positions[idx], label, fills[idx])
        if idx < 5:
            x1, y1, x2, y2 = positions[idx]
            nx1, ny1, _, _ = positions[idx + 1]
            if idx == 2:
                draw.line((985, 320, 985, 365), fill="#38BDF8", width=5)
            else:
                draw.line((x2 + 10, (y1 + y2) // 2, nx1 - 10, (ny1 + positions[idx + 1][3]) // 2), fill="#38BDF8", width=5)
    draw.rounded_rectangle((54, 620, 1146, 670), radius=18, fill="#DFF4FF")
    draw.text((78, 632), "Teacher rule: study the model, perform one guided action, evaluate, then improve.", font=_font(24), fill="#0F172A")
    img.save(path)
    return path


VISUAL_SPECS = {
    "canva_layout_diagram.png": ("Canva Layout Diagram", ["Canvas", "Background", "Text", "Elements", "Group/Lock", "Export"]),
    "color_rule_diagram.png": ("60-30-10 Color Rule", ["60% Base", "30% Secondary", "10% Accent", "Type Scale", "Grid", "Review"]),
    "layer_mask_diagram.png": ("Layer Mask Diagram", ["Photo", "Selection", "Mask", "Adjustment", "Blend", "Export"]),
    "prompt_anatomy_diagram.png": ("Prompt Anatomy", ["Subject", "Style", "Medium", "Lighting", "Framing", "Aspect"]),
    "drawing_layer_stack_diagram.png": ("Drawing Layer Stack", ["Sketch", "Line Art", "Base Color", "Shadow", "Highlight", "PNG"]),
    "mixed_media_workflow_diagram.png": ("Mixed-Media Workflow", ["Draw", "Export PNG", "Compose", "Blend Modes", "Texture", "Grade"]),
    "character_design_workflow_diagram.png": ("Character Workflow", ["Brief", "AI Concept", "Paint Over", "Outfit", "Prop", "Sheet"]),
    "movie_poster_layer_stack.png": ("Movie Poster Stack", ["Photos", "Masks", "Shadows", "Color Grade", "Type", "Mockup"]),
    "midjourney_consistency_map.png": ("Consistency Map", ["Master Prompt", "--cref", "--sref", "Angles", "Vary Region", "Comic"]),
    "portfolio_case_study_layout.png": ("Portfolio Case Study", ["Cover", "Brief", "Process", "Mockups", "Finals", "Reflection"]),
}


def ensure_visuals():
    for filename, (title, labels) in VISUAL_SPECS.items():
        make_diagram(filename, title, labels)


def render_visual(module):
    ensure_visuals()
    path = VISUAL_DIR / module["visual"]
    st.image(str(path), caption=module["visual_title"], width="stretch")

