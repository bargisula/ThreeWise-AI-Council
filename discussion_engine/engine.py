# 檔案：multiLLM/discussion_engine/engine.py

from llm_agents.anthropic_agent import AnthropicAgent
from llm_agents.gemini_agent import GeminiAgent
from llm_agents.groq_agent import GroqAgent

def get_agents():
    return [
        AnthropicAgent(role="Critic"),
        GeminiAgent(role="Refiner"),
        GroqAgent(role="Explorer")
    ]

def run_discussion():
    agents = get_agents()
    # 可加入 Streamlit UI 控制：回合數、主題、模型選擇
    # 並在每回合顯示 agent 回應與交互
