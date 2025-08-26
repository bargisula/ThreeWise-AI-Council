import os
from dotenv import load_dotenv

REQUIRED_KEYS = [
    "ANTHROPIC_API_KEY",
    "GEMINI_API_KEY",
    "GROQ_API_KEY"
]

def load_env(env_path=".env", verbose=True, show_values=False):
    if not os.path.exists(env_path):
        raise FileNotFoundError(f"❌ 找不到 .env 檔案：{env_path}")

    load_dotenv(dotenv_path=env_path)

    missing = []
    for key in REQUIRED_KEYS:
        value = os.getenv(key)
        if value is None or value.strip() == "":
            missing.append(key)
        elif verbose:
            print(f"✅ {key} 已載入" + (f": {value}" if show_values else ""))

    if missing:
        raise EnvironmentError(f"❌ 以下金鑰缺失或為空：{', '.join(missing)}")

def get_env(key, default=None):
    return os.getenv(key, default)
