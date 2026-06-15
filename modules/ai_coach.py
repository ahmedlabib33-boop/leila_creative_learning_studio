import os
import requests
from dotenv import load_dotenv
from .app_config import DEFAULT_DEEPSEEK_MODEL, DEFAULT_OPENAI_MODEL

load_dotenv()


def get_openai_key():
    try:
        import streamlit as st
        return st.secrets.get("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY", "")
    except Exception:
        return os.getenv("OPENAI_API_KEY", "")


def get_deepseek_key():
    try:
        import streamlit as st
        return st.secrets.get("DEEPSEEK_API_KEY") or os.getenv("DEEPSEEK_API_KEY", "")
    except Exception:
        return os.getenv("DEEPSEEK_API_KEY", "")


def get_api_key():
    return get_openai_key() or get_deepseek_key()


def get_provider_config():
    if get_openai_key():
        return {
            "provider": "ChatGPT",
            "base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/"),
            "model": os.getenv("OPENAI_MODEL", DEFAULT_OPENAI_MODEL),
            "api_key": get_openai_key(),
        }
    if get_deepseek_key():
        return {
            "provider": "DeepSeek",
            "base_url": os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/"),
            "model": os.getenv("DEEPSEEK_MODEL", DEFAULT_DEEPSEEK_MODEL),
            "api_key": get_deepseek_key(),
        }
    return {"provider": "Offline", "base_url": "", "model": "", "api_key": ""}


def fallback_response(prompt=""):
    return (
        "Offline coach mode: follow one clear idea, one tool, and one output. "
        "Make a simple first version, evaluate color, typography, layout, alignment, spacing, and creativity, "
        "then improve only the weakest two parts. "
        f"Next step for this request: {prompt[:180] or 'create one small practical design today.'}"
    )


def call_ai(messages, temperature=0.7):
    config = get_provider_config()
    if not config["api_key"]:
        return fallback_response(messages[-1].get("content", "") if messages else "")
    try:
        response = requests.post(
            f"{config['base_url']}/chat/completions",
            headers={"Authorization": f"Bearer {config['api_key']}", "Content-Type": "application/json"},
            json={"model": config["model"], "messages": messages, "temperature": temperature},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as exc:
        return f"{fallback_response()} API note: {exc}"


def improve_prompt(weak_prompt):
    return call_ai([
        {"role": "system", "content": "You are a kind graphic design prompt coach. Improve prompts using subject, style, color, lighting, mood, composition, background, and quality. Keep it practical."},
        {"role": "user", "content": weak_prompt},
    ])


def generate_feedback(design_description, rubric_scores):
    return call_ai([
        {"role": "system", "content": "Give short kind design feedback with strengths, weak points, exact improvement actions, and next practice task."},
        {"role": "user", "content": f"Design: {design_description}\nScores: {rubric_scores}"},
    ])


def generate_weekly_plan(level, available_minutes):
    return call_ai([
        {"role": "system", "content": "Create a simple 7-day graphic design practice plan. Use the 20% explain, 20% examples, 60% doing method."},
        {"role": "user", "content": f"Level: {level}. Minutes per day: {available_minutes}."},
    ])


def generate_character_idea(style, personality):
    return call_ai([
        {"role": "system", "content": "Create original character design briefs with shape language, palette, outfit, pose, expression, and backstory. Do not copy existing characters."},
        {"role": "user", "content": f"Style: {style}. Personality: {personality}."},
    ])
