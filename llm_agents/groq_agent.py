# 檔案路徑：multiLLM/llm_agents/groq_agent.py (替換原有的)
# AI三賢會 2.0 - 增強版 Groq Agent，支持角色描述，強化中文回應

import groq
import os

class GroqAgent:
    def __init__(self, model="llama3-8b-8192", role=None, description=None):
        self.model = model
        self.role = role
        self.description = description
        self.client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self, prompt):
        try:
            if self.role and self.description:
                final_prompt = f"""你是一個{self.role}。你的專業特色是：{self.description}

請務必用繁體中文回應。這非常重要，你的回答必須100%使用繁體中文。

{prompt}

重要提醒：
1. 回答必須完全使用繁體中文
2. 體現{self.role}的專業特色  
3. 展現{self.description}的特點
4. 提供有價值的專業見解

再次強調：請用繁體中文回答，不要使用英文。"""
            else:
                final_prompt = f"請務必用繁體中文回應：{prompt}"
            
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": final_prompt}],
                model=self.model,
                temperature=0.1  # 降低隨機性以更好遵循中文指令
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Groq API 錯誤: {str(e)}"