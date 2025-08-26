# 檔案：anthropic_agent.py

import anthropic
import os

class AnthropicAgent:
    def __init__(self, model="claude-3-haiku-20240307", role=None):
        self.model = model
        self.role = role
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def generate(self, prompt):
        try:
            # 在 prompt 中使用 self.role (如果存在)
            if self.role:
                system_prompt = f"""你是一個{self.role}。請務必用繁體中文回應。

作為{self.role}，你的特色是：
- 進行深度的批判性思考和分析
- 質疑問題的各個方面
- 提供理性和邏輯性的觀點
- 挖掘問題的深層次含義

請用繁體中文詳細分析以下內容：

{prompt}

注意：請確保你的回答完全使用繁體中文，展現批判性思維。"""
                final_prompt = system_prompt
            else:
                final_prompt = f"請務必用繁體中文回應以下內容：\n\n{prompt}"
            
            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                temperature=0.7,
                messages=[
                    {"role": "user", "content": final_prompt}
                ]
            )
            return response.content[0].text
        except Exception as e:
            return f"Anthropic API 錯誤: {str(e)}"