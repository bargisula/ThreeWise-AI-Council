# 檔案路徑：multiLLM/llm_agents/gemini_agent.py (替換原有的)
# AI三賢會 2.0 - 增強版 Gemini Agent，支持角色描述

import google.generativeai as genai
import os

class GeminiAgent:
    def __init__(self, model="gemini-1.5-flash", role=None, description=None):
        self.model_name = model
        self.role = role
        self.description = description
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = genai.GenerativeModel(model)

    def generate(self, prompt):
        try:
            if self.role and self.description:
                final_prompt = f"""你是一個{self.role}。你的專業特色是：{self.description}

請務必用繁體中文回應，並充分展現你作為{self.role}的專業視角。

{prompt}

重要：請確保回答完全使用繁體中文，並體現出{self.description}的專業特色。"""
            else:
                final_prompt = f"請用繁體中文回應：{prompt}"
            
            response = self.model.generate_content(final_prompt)
            return response.text
        except Exception as e:
            return f"Gemini API 錯誤: {str(e)}"