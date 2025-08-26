# 檔案路徑：multiLLM/utils/env_validator.py
# 功能：驗證並修復所有 agent 所需的 API 金鑰 (.env)，避免中文亂碼與執行錯誤

import os
from dotenv import load_dotenv

ENV_PATH = ".env"

# 所有 agent 所需的金鑰與格式規則
REQUIRED_KEYS = {
    "GROQ_API_KEY": lambda k: k.startswith("gsk_"),
    "ANTHROPIC_API_KEY": lambda k: k.startswith("sk-"),
    "GEMINI_API_KEY": lambda k: k.startswith("AIza"),
}

def validate_env_keys():
    load_dotenv()
    missing_keys = []

    for key, validator in REQUIRED_KEYS.items():
        value = os.getenv(key)
        if not value or not validator(value):
            missing_keys.append(key)

    if not missing_keys:
        print("✅ 所有 API 金鑰已成功載入")
        return

    print("⚠️ 以下金鑰缺失或格式錯誤，將引導您修復：")
    for key in missing_keys:
        print(f" - {key}")

    try:
        with open(ENV_PATH, "a", encoding="utf-8") as f:
            for key in missing_keys:
                user_input = input(f"請輸入 {key}：").strip()
                if not REQUIRED_KEYS[key](user_input):
                    print(f"❌ {key} 格式錯誤，請確認後重新執行")
                    continue
                f.write(f"\n{key}={user_input}")
                print(f"✅ {key} 已寫入 .env")
        print("📦 修復完成，請重新啟動應用程式")
    except Exception as e:
        print("❌ 寫入 .env 失敗：", e)