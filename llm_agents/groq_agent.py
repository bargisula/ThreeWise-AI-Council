import groq
import os

class GroqAgent:
    def __init__(self, model="llama3-8b-8192", role=None):
        self.model = model
        self.role = role
        self.client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self, prompt):
        try:
            if self.role:
                final_prompt = f"""你是一個{self.role}。請務必用繁體中文回應。

作為{self.role}，你的特色是：
- 提供創新的想法和突破性思維
- 探索問題的多種可能性
- 從不同角度分析問題
- 提出富有創意的解決方案

請用繁體中文詳細回應以下內容：

{prompt}

注意：請確保你的回答完全使用繁體中文，內容要有創新性和探索性。"""
            else:
                final_prompt = f"請務必用繁體中文回應以下內容：\n\n{prompt}"
            
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": final_prompt}],
                model=self.model
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Groq API 錯誤: {str(e)}"