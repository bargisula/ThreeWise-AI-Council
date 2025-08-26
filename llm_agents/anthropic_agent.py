# 檔案路徑：multiLLM/llm_agents/anthropic_agent.py (替換原有的)
# AI三賢會 2.0 - 增強版 Anthropic Agent，支持角色描述

import anthropic
import os

class AnthropicAgent:
    def __init__(self, model="claude-3-haiku-20240307", role=None, description=None):
        self.model = model
        self.role = role
        self.description = description
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    def generate(self, prompt):
        try:
            if self.role and self.description:
                final_prompt = f"""你是一個{self.role}。你的專業特色是：{self.description}

請務必用繁體中文回應，並充分展現你作為{self.role}的專業視角。

{prompt}

重要：請確保你的回答完全使用繁體中文，並體現出{self.description}的專業特色。"""
            else:
                final_prompt = f"請用繁體中文回應：{prompt}"
                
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