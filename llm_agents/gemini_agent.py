import google.generativeai as genai
import os

class GeminiAgent:
    def __init__(self, model="gemini-1.5-flash", role=None):
        self.model_name = model
        self.role = role
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = genai.GenerativeModel(model)

    def generate(self, prompt):
        try:
            if self.role:
                final_prompt = f"""你是一個{self.role}。請務必用繁體中文回應。

作為{self.role}，你的特色是：
- 提供實用的優化建議
- 改進現有的方案和流程
- 注重效率和實用性
- 給出可操作的具體建議

請用繁體中文詳細回應以下內容：

{prompt}

注意：請確保你的回答完全使用繁體中文，重點提供優化和改進的建議。"""
            else:
                final_prompt = f"請務必用繁體中文回應以下內容：\n\n{prompt}"
            
            response = self.model.generate_content(final_prompt)
            return response.text
        except Exception as e:
            return f"Gemini API 錯誤: {str(e)}"