from datetime import datetime, timedelta
from .database import connect
from .app_config import STUDENT_NAME, DEFAULT_GOAL, DEFAULT_LEVEL, DEFAULT_DAILY_MINUTES, DEFAULT_DEEPSEEK_MODEL
from .learning_content import ROADMAP, PRINCIPLES


def seed_if_needed():
    with connect() as conn:
        count = conn.execute("SELECT COUNT(*) FROM modules").fetchone()[0]
        if count:
            return
        now = datetime.now().isoformat(timespec="seconds")
        conn.execute(
            "INSERT INTO students(name,age,goal,current_level,created_at) VALUES(?,?,?,?,?)",
            (STUDENT_NAME, None, DEFAULT_GOAL, DEFAULT_LEVEL, now),
        )
        module_ids = {}
        for item in ROADMAP:
            cur = conn.execute(
                "INSERT INTO modules(order_no,module_name,main_tool,description,level,estimated_days,status) VALUES(?,?,?,?,?,?,?)",
                (item["order"], item["focus"], item["tool"], item["objective"], DEFAULT_LEVEL if item["order"] <= 5 else "Growing", item["days"], "In Progress" if item["order"] == 1 else "Not Started"),
            )
            module_ids[item["order"]] = cur.lastrowid
        for name, p in PRINCIPLES.items():
            conn.execute(
                """INSERT INTO lessons(module_id,lesson_title,concept,explanation,bad_example,good_example,
                why_good_is_better,practice_instruction,expected_output,difficulty,status)
                VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
                (module_ids[2], name, name, p["meaning"], p["bad"], p["good"], p["reason"], p["task"], "One recreated example and one original version", DEFAULT_LEVEL, "Not Started"),
            )
        lessons = [
            (1, "Canva Template Confidence", "Study one professional template, then recreate it from zero.", "Recreated Canva post"),
            (1, "Canva Text and Spacing", "Practice headings, body text, and clean spacing.", "Quote poster"),
            (3, "Photopea Layer Logic", "Use layers to separate background, image, and text.", "Before/after edit"),
            (4, "AI Prompt Formula", "Use subject, style, color, lighting, mood, composition, background, and quality.", "Saved strong prompt"),
            (5, "ibisPaint Clean Line Art", "Use stabilizer, sketch layer, line layer, and color layer.", "Transparent PNG icon set"),
            (7, "Character Thinking", "Plan shape, silhouette, color, expression, outfit, pose, and backstory.", "Final character sheet"),
            (8, "Photoshop Essential Workflow", "Use layers, masks, adjustment layers, smart objects, and export formats.", "Portfolio-quality poster"),
            (10, "Portfolio Curation", "Select, improve, describe, and present best work.", "Portfolio report"),
        ]
        for order, title, instruction, output in lessons:
            conn.execute(
                """INSERT INTO lessons(module_id,lesson_title,concept,explanation,bad_example,good_example,
                why_good_is_better,practice_instruction,expected_output,difficulty,status)
                VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
                (module_ids[order], title, title, instruction, "Rushed work without clear plan", "Planned work with one concept, one output, one improvement", "It is focused and easier to improve.", instruction, output, DEFAULT_LEVEL, "Not Started"),
            )
        task_map = {
            1: ["Create a motivational Instagram post", "Create a quote poster", "Create a study announcement post", "Create a beauty brand post", "Create a simple carousel cover"],
            3: ["Remove background from an image", "Change image colors", "Create a before/after edit", "Add text over an image professionally", "Create a simple poster from scratch"],
            4: ["Generate 5 image ideas from one concept", "Improve a weak prompt into a strong prompt", "Generate a background for a poster", "Generate character style references", "Generate a moodboard for a brand"],
            5: ["Draw 5 simple icons", "Draw a cute object set", "Draw a simple face expression sheet", "Draw one small character", "Turn one sketch into a clean digital drawing"],
            7: ["Design a shy but brave character", "Create 3 expressions", "Create 3 outfit options", "Create a character color palette", "Create a final character sheet"],
            8: ["Create a non-destructive Photoshop poster", "Apply adjustment layers to improve colors", "Export a portfolio-quality image"],
            10: ["Choose 6 best works", "Write descriptions for portfolio items", "Export portfolio summary"],
        }
        due = datetime.now()
        for order, tasks in task_map.items():
            for idx, title in enumerate(tasks):
                conn.execute(
                    """INSERT INTO tasks(module_id,lesson_id,task_title,task_description,output_type,due_date,status,score,feedback,created_at,completed_at)
                    VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
                    (module_ids[order], None, title, "Learning cycle: understand, study one example, recreate, make own version, save the guided result, evaluate, improve, and add the best result to portfolio.", "Design output", (due + timedelta(days=idx + order)).date().isoformat(), "Not Started", None, "", now, None),
                )
        defaults = {
            "student_name": STUDENT_NAME,
            "goal": DEFAULT_GOAL,
            "daily_minutes": str(DEFAULT_DAILY_MINUTES),
            "current_level": DEFAULT_LEVEL,
            "theme_mode": "Blush",
            "deepseek_model": DEFAULT_DEEPSEEK_MODEL,
        }
        for key, value in defaults.items():
            conn.execute("INSERT OR REPLACE INTO settings(key,value) VALUES(?,?)", (key, value))
        conn.commit()
