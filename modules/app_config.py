import os

APP_NAME = os.getenv("APP_NAME", "Leila Creative Learning Studio")
STUDENT_NAME = os.getenv("STUDENT_NAME", "Leila")
DEVELOPER_CREDIT = os.getenv("DEVELOPER_CREDIT", "Designed and developed by Beba in professional care.")
DEFAULT_GOAL = os.getenv("DEFAULT_GOAL", "Build a confident graphic design portfolio")
DEFAULT_LEVEL = os.getenv("DEFAULT_LEVEL", "Beginner")
DEFAULT_DAILY_MINUTES = int(os.getenv("DEFAULT_DAILY_MINUTES", "45"))
DEFAULT_DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
DEFAULT_OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5-chat-latest")

APP_COPY = {
    "home_title": "Welcome back, Talented Leila",
    "home_subtitle": (
        "This complete learning path was designed by Beba after deeply analyzing what the creative market asks for, "
        "and after noticing the special talent already living inside you. {developer_credit}"
    ),
    "motivation": (
        "From Beba: when your reason is strong, practice becomes lighter. Follow the studio, finish one guided design, "
        "and let every version become cleaner than the last."
    ),
    "weekly_focus": "This week's focus: Canva confidence, typography, and one finished guided output.",
    "portfolio_empty": "No portfolio items yet. Save a guided studio result from any learning slide.",
}

SLIDE_TITLES = [
    "Home Dashboard",
    "Learning Roadmap",
    "Canva Studio",
    "Design Principles",
    "Photopea Lab",
    "AI Creative Lab",
    "ibisPaint Drawing Lab",
    "Illustration Workflow",
    "Photoshop Workflow",
    "Character Design Studio",
    "Advanced AI Style",
    "Weekly Plan",
    "Task Board",
    "Portfolio",
    "Teacher Evaluation",
    "AI Coach",
    "Progress Analytics",
    "Settings",
    "Creative Design Academy",
]

LEVEL_OPTIONS = ["Beginner", "Growing", "Confident", "Portfolio Ready"]
TASK_DIFFICULTY_OPTIONS = ["All", "Beginner", "Growing", "Challenge"]
WEEKLY_DIFFICULTY_OPTIONS = ["Gentle", "Normal", "Challenge"]
MOOD_OPTIONS = ["Calm", "Focused", "Tired", "Excited"]
THEME_OPTIONS = ["Blush", "Lavender", "Pearl"]
TASK_STATUSES = ["Not Started", "In Progress", "Studio Draft", "Evaluated", "Improved", "Added to Portfolio"]
PORTFOLIO_CATEGORIES = [
    "Instagram Posts",
    "Posters",
    "Carousel Covers",
    "Brand Posts",
    "Photo Edits",
    "AI Prompts",
    "Digital Drawings",
    "Icons",
    "Character Designs",
    "Final Projects",
]
DESIGN_TOOLS = ["Canva", "Photopea", "DALL-E", "Leonardo AI", "Midjourney", "ibisPaint", "Photoshop"]
FILE_TYPES = ["png", "jpg", "jpeg", "pdf"]
IMAGE_TYPES = ["png", "jpg", "jpeg"]

CANVA_SKILLS = [
    ("Templates", "Start without fear by studying structure first."),
    ("Text editing", "Headings, body text, and spacing."),
    ("Color palettes", "Match colors professionally."),
    ("Layout", "Arrange text and images correctly."),
    ("Exporting", "PNG, JPG, and PDF quality."),
    ("Social posts", "Instagram posts, stories, and simple ads."),
]
CANVA_WORKSHEET_FIELDS = [
    "Main message",
    "Colors used",
    "Font style",
    "Headline position",
    "Visual hierarchy",
    "What makes it professional",
    "What {student_name} will recreate",
]
PHOTOPEA_CHECKLIST = [
    "Layers: background, image, text, effects",
    "Selection tools: isolate the object",
    "Background removal: clean edges",
    "Image adjustment: brightness, contrast, colors",
    "Text effects: readable poster text",
    "Export: PNG/JPG/PDF",
]
IBISPAINT_SKILLS = ["Brushes", "Sketch layer", "Line layer", "Color layer", "Stabilizer", "Transparent PNG export"]
DRAWING_CHALLENGES = ["5 simple icons", "Cute object set", "Face expression sheet", "Small character", "Clean digital drawing"]
PHOTOSHOP_SKILLS = ["Layers", "Masks", "Adjustment layers", "Smart objects", "Export formats"]
CHARACTER_AREAS = ["Shape language", "Silhouette", "Color psychology", "Expressions", "Outfit", "Pose", "Backstory"]
COLOR_OPTIONS = ["rose", "lavender", "gold", "navy", "mint", "cream"]
COACH_MODES = [
    "Ask a design question",
    "Improve my prompt",
    "Give me feedback",
    "Create a Canva post idea",
    "Create character idea",
    "Create a weekly plan",
    "Explain a design principle simply",
    "Turn my weak design idea into a strong project",
]
EVALUATION_LABELS = {
    "color_score": "Color: matching, professional palette, readable contrast",
    "typography_score": "Typography: readable, hierarchy, balanced sizes",
    "layout_score": "Layout: organized, clear message, balanced composition",
    "hierarchy_score": "Visual hierarchy: first read and focal point",
    "alignment_score": "Alignment: clean and lined up",
    "spacing_score": "Spacing: breathes and has enough white space",
    "creativity_score": "Creativity: unique and personal",
}
DEMO_WEEKLY_MINUTES = [25, 35, 40, 30, 45, 50, 20]
DEMO_EVALUATION = {
    "color_score": 7,
    "typography_score": 6,
    "layout_score": 7,
    "alignment_score": 6,
    "spacing_score": 7,
    "creativity_score": 8,
}

TOOL_CONNECTIONS = {
    "Canva": {
        "model": "Built-in social post model",
        "inside_program": "Leila edits headline, support text, hierarchy, color balance, and export readiness inside this studio.",
        "real_tool": "When she opens Canva later, she repeats the exact same structure: template study, recreate, edit, check, save.",
        "account_label": "Create or open Leila's Canva account",
        "signup_url": "https://www.canva.com/signup/",
        "launch_url": "https://www.canva.com/",
        "signin_note": "Create the Canva account in the browser once. After that, the browser keeps Leila signed in when cookies are allowed.",
        "steps": [
            "Look at the built-in model canvas first.",
            "Change only the headline and support message.",
            "Check that the biggest text is the first thing the eye sees.",
            "Confirm colors are readable and not crowded.",
            "Save the studio result to portfolio.",
        ],
    },
    "Photopea": {
        "model": "Built-in layer editing model",
        "inside_program": "Leila learns the layer order, before/after logic, text overlay, and export quality without searching for files.",
        "real_tool": "In Photopea, she will create the same layer stack: background, image/mask, text, adjustment, export.",
        "account_label": "Open Photopea editor",
        "signup_url": "https://www.photopea.com/",
        "launch_url": "https://www.photopea.com/",
        "signin_note": "Photopea can be used directly in the browser. If an account is used, keep that browser profile signed in.",
        "steps": [
            "Read the layer stack shown by the teacher.",
            "Tick each layer skill only after understanding its job.",
            "Compare the built-in before and after cards.",
            "Name the weakest part of the edit.",
            "Save the improved layer practice to portfolio.",
        ],
    },
    "AI Creative Lab": {
        "model": "Built-in prompt engine",
        "inside_program": "Leila builds prompts by filling subject, style, palette, lighting, mood, composition, background, and quality.",
        "real_tool": "In DALL-E, Leonardo, or Midjourney, she copies only the final strong prompt after the studio has cleaned it.",
        "account_label": "Create or open the AI image account",
        "signup_url": "https://chatgpt.com/",
        "launch_url": "https://chatgpt.com/",
        "signin_note": "Use the browser sign-in for ChatGPT or the chosen image tool. The studio saves only the setup status, not passwords.",
        "steps": [
            "Start with one original subject.",
            "Add style and color palette.",
            "Add lighting, mood, composition, and background.",
            "Remove copying language and stolen character references.",
            "Save the final prompt as a portfolio planning asset.",
        ],
    },
    "ibisPaint": {
        "model": "Built-in drawing layer board",
        "inside_program": "Leila follows sketch, line, color, shading, and transparent export order.",
        "real_tool": "In ibisPaint, she creates the same layers and draws the teacher challenge in that exact sequence.",
        "account_label": "Open ibisPaint learning page",
        "signup_url": "https://ibispaint.com/",
        "launch_url": "https://ibispaint.com/",
        "signin_note": "Use the same device/browser account where possible. The app records that setup is done and keeps the next step visible.",
        "steps": [
            "Sketch simple shapes first.",
            "Create clean line art on a separate layer.",
            "Add flat colors before shadows.",
            "Use stabilizer for cleaner lines.",
            "Save the finished asset to portfolio.",
        ],
    },
    "Illustration Workflow": {
        "model": "Built-in illustration pipeline model",
        "inside_program": "Leila connects sketch, clean line, color, shading, background, and final composition in one guided workflow.",
        "real_tool": "In ibisPaint and Photopea, she repeats the same pipeline: draw asset, export PNG, compose poster, check final balance.",
        "account_label": "Open the illustration tool pair",
        "signup_url": "https://ibispaint.com/",
        "launch_url": "https://www.photopea.com/",
        "signin_note": "Use ibisPaint for drawing assets and Photopea for composition. Keep both browser/app sessions signed in on Leila's device.",
        "steps": [
            "Start with a simple sketch idea.",
            "Turn it into clean line art.",
            "Add flat colors and one shadow direction.",
            "Place the PNG into a poster composition.",
            "Evaluate the final illustration as one complete design.",
        ],
    },
    "Photoshop": {
        "model": "Built-in non-destructive workflow",
        "inside_program": "Leila learns smart objects, masks, adjustment layers, and export thinking before opening Photoshop.",
        "real_tool": "In Photoshop, she follows only this workflow, not every Photoshop tool.",
        "account_label": "Create or open Adobe account",
        "signup_url": "https://account.adobe.com/",
        "launch_url": "https://www.adobe.com/products/photoshop.html",
        "signin_note": "Sign in through Adobe in the browser or Creative Cloud app. This studio keeps the workflow and setup status only.",
        "steps": [
            "Place artwork as a smart object.",
            "Use a mask instead of deleting.",
            "Use adjustment layers for color.",
            "Check export size and clarity.",
            "Save only the portfolio-quality version.",
        ],
    },
    "Character Design": {
        "model": "Built-in character sheet model",
        "inside_program": "Leila follows shape language, silhouette, palette, expression, outfit, pose, and backstory.",
        "real_tool": "In ibisPaint and AI reference tools, she uses the same brief to create original character sheets.",
        "account_label": "Open character creation tools",
        "signup_url": "https://ibispaint.com/",
        "launch_url": "https://chatgpt.com/",
        "signin_note": "Use ibisPaint for drawing and ChatGPT or another AI tool for original reference prompts. The studio never saves passwords.",
        "steps": [
            "Use the teacher shape language.",
            "Build a recognizable silhouette.",
            "Apply the fixed palette.",
            "Create expression and outfit variations.",
            "Write the backstory and save the final sheet.",
        ],
    },
    "Advanced AI Style": {
        "model": "Built-in style exploration board",
        "inside_program": "Leila studies style direction, palette, lighting, mood, composition, and prompt variations before using advanced AI tools.",
        "real_tool": "In Midjourney or other advanced AI tools, she tests only the approved prompt directions and never copies artists or characters.",
        "account_label": "Open advanced AI style tool",
        "signup_url": "https://www.midjourney.com/",
        "launch_url": "https://www.midjourney.com/",
        "signin_note": "Create the account in the browser once, then keep that browser profile signed in. Save only approved style prompts here.",
        "steps": [
            "Choose one subject and one visual mood.",
            "Create three style directions from the same subject.",
            "Compare which direction supports the design goal.",
            "Write one final advanced prompt.",
            "Save the best style direction to portfolio planning.",
        ],
    },
}
