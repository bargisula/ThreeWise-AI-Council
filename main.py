from utils.env_validator import validate_env_keys

validate_env_keys()


from llm_agents.anthropic_agent import AnthropicAgent
from llm_agents.gemini_agent import GeminiAgent
from llm_agents.groq_agent import GroqAgent

def run_discussion(initial_prompt, rounds=2):
    agents = [
        ("Claude (Anthropic)", AnthropicAgent()),
        ("Gemini 1.5 Flash", GeminiAgent()),
        ("Groq Mixtral", GroqAgent())
    ]

    context = initial_prompt

    for round_num in range(rounds):
        print(f"\n🔁 第 {round_num + 1} 輪討論開始")
        for name, agent in agents:
            print(f"\n🤖 {name} 回覆：")
            context = agent.generate(context)
            print(context)

    print("\n✅ 討論結束。你可以選擇是否進行下一輪，或將結果匯出。")

def main():
    try:
        load_env(verbose=True, show_values=False)
    except Exception as e:
        print(f"❌ 環境載入失敗：{e}")
        return

    print("🧠 歡迎使用多模型討論系統")
    user_input = input("請輸入你的構想或問題：\n")
    run_discussion(user_input, rounds=2)

if __name__ == "__main__":
    main()
