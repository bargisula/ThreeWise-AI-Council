# 檔案路徑：multiLLM/app.py (替換原有的 app.py)
# AI三賢會 2.0 (ThreeWise AI Council 2.0) - 動態角色與累積對話系統

import streamlit as st
import json
from datetime import datetime
from utils.env_validator import validate_env_keys
from llm_agents.anthropic_agent import AnthropicAgent
from llm_agents.gemini_agent import GeminiAgent
from llm_agents.groq_agent import GroqAgent

# 驗證環境變數
validate_env_keys()

# 定義預設角色模板
DEFAULT_ROLES = {
    "通用討論": {
        "role1": {"name": "批判思考專家", "description": "深度分析問題，提出質疑和挑戰，尋找邏輯漏洞"},
        "role2": {"name": "改進優化專家", "description": "提供實用建議，優化解決方案，注重可行性"},
        "role3": {"name": "創新探索專家", "description": "突破傳統思維，提供創意想法，探索新可能性"}
    },
    "程式開發": {
        "role1": {"name": "程式生成專家", "description": "負責編寫高質量代碼，遵循最佳實踐，確保功能實現"},
        "role2": {"name": "程式審查專家", "description": "檢視代碼品質，發現潛在問題，提出改進建議"},
        "role3": {"name": "測試優化專家", "description": "設計測試方案，優化程式效能，確保穩定性"}
    },
    "商業策略": {
        "role1": {"name": "市場分析師", "description": "分析市場趨勢，競爭環境，識別機會和威脅"},
        "role2": {"name": "策略規劃師", "description": "制定具體可行的商業策略和執行計劃"},
        "role3": {"name": "風險評估師", "description": "評估潜在風險，提出風險管控措施"}
    },
    "創意設計": {
        "role1": {"name": "創意發想師", "description": "產生原創想法，突破設計界限，追求創新表達"},
        "role2": {"name": "用戶體驗師", "description": "從用戶角度評估設計，確保易用性和滿意度"},
        "role3": {"name": "實現可行師", "description": "評估技術可行性，提出實現方案和成本控制"}
    },
    "學術研究": {
        "role1": {"name": "理論研究員", "description": "深入理論分析，提供學術觀點，確保嚴謹性"},
        "role2": {"name": "實證分析師", "description": "進行數據分析，驗證假設，提供證據支持"},
        "role3": {"name": "應用轉化師", "description": "將研究成果轉化為實際應用，評估現實價值"}
    }
}

def get_agents_with_roles(anthropic_model, gemini_model, groq_model, roles):
    """根據選定角色創建代理"""
    return [
        (f"🎯 {roles['role1']['name']}", AnthropicAgent(model=anthropic_model, role=roles['role1']['name'], description=roles['role1']['description'])),
        (f"🔧 {roles['role2']['name']}", GeminiAgent(model=gemini_model, role=roles['role2']['name'], description=roles['role2']['description'])),
        (f"💡 {roles['role3']['name']}", GroqAgent(model=groq_model, role=roles['role3']['name'], description=roles['role3']['description']))
    ]

def run_discussion_v2(initial_prompt, rounds=2, anthropic_model="claude-3-haiku-20240307", 
                     gemini_model="gemini-1.5-flash", groq_model="llama3-8b-8192", roles=None):
    """執行 2.0 版多輪累積討論"""
    agents = get_agents_with_roles(anthropic_model, gemini_model, groq_model, roles)
    
    # 初始化會話狀態
    if 'current_discussion_v2' not in st.session_state:
        st.session_state['current_discussion_v2'] = []
    
    # 清空當前討論記錄
    st.session_state['current_discussion_v2'] = []
    
    # 記錄初始問題
    st.session_state['current_discussion_v2'].append({
        "speaker": "用戶",
        "content": initial_prompt,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    
    # 累積對話歷史（關鍵特色）
    conversation_history = f"原始問題：{initial_prompt}\n\n"
    
    try:
        for round_num in range(rounds):
            st.markdown(f"### 🎯 第 {round_num + 1} 輪專家會議")
            
            for agent_idx, (name, agent) in enumerate(agents):
                with st.spinner(f"⏳ {name} 正在思考中..."):
                    try:
                        # 2.0 核心：累積上下文
                        if round_num == 0 and agent_idx == 0:
                            # 第一個專家只看原始問題
                            context = f"針對以下問題進行專業分析：{initial_prompt}"
                        else:
                            # 其他專家看到完整對話歷史
                            context = f"以下是完整討論內容，請基於所有信息進行分析：\n{conversation_history}"
                        
                        response = agent.generate(context)
                        
                        # 顯示回覆
                        st.markdown(f"#### {name}")
                        st.write(response)
                        st.markdown("---")
                        
                        # 記錄到會話
                        st.session_state['current_discussion_v2'].append({
                            "speaker": name,
                            "content": response,
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "round": round_num + 1
                        })
                        
                        # 更新累積歷史（關鍵！）
                        conversation_history += f"{name}的觀點：\n{response}\n\n"
                        
                    except Exception as e:
                        st.error(f"❌ {name} 錯誤: {str(e)}")
                        continue
    
    except Exception as e:
        st.error(f"❌ 會議錯誤: {str(e)}")
    
    st.success("🎉 AI三賢會 2.0 會議結束！")

# Streamlit 界面
st.set_page_config(page_title="AI三賢會 2.0", page_icon="🧠", layout="wide")

st.title("🧠 AI三賢會 2.0")
st.caption("*ThreeWise AI Council 2.0* - 動態角色、累積對話、專業協作")

# 側邊欄
with st.sidebar:
    st.markdown("## ⚙️ 2.0 設置")
    
    # 場景選擇
    scenario = st.selectbox(
        "🎭 選擇專業場景：",
        list(DEFAULT_ROLES.keys()),
        help="選擇適合你問題的專家組合"
    )
    
    selected_roles = DEFAULT_ROLES[scenario]
    
    # 顯示當前角色
    st.markdown("### 👥 當前專家組合：")
    st.info(f"🎯 {selected_roles['role1']['name']}\n{selected_roles['role1']['description']}")
    st.info(f"🔧 {selected_roles['role2']['name']}\n{selected_roles['role2']['description']}")
    st.info(f"💡 {selected_roles['role3']['name']}\n{selected_roles['role3']['description']}")
    
    # 模型選擇
    st.markdown("### 🤖 AI模型：")
    anthropic_model = st.selectbox("專家一：", ["claude-3-haiku-20240307"])
    gemini_model = st.selectbox("專家二：", ["gemini-1.5-flash"])
    groq_model = st.selectbox("專家三：", ["llama3-8b-8192", "llama3-70b-8192"])
    
    # 討論輪數
    rounds = st.slider("討論輪數：", 1, 5, 2)

# 主界面
user_input = st.text_area("💭 描述你的問題：", height=150, 
                         placeholder=f"例如：{scenario}相關的問題...")

if st.button("🚀 召開 2.0 專家會議", type="primary"):
    if user_input.strip():
        st.info(f"🎭 {scenario}專家會議開始...")
        run_discussion_v2(user_input.strip(), rounds, anthropic_model, 
                          gemini_model, groq_model, selected_roles)
    else:
        st.warning("請輸入問題")

# 顯示當前討論
if 'current_discussion_v2' in st.session_state and st.session_state['current_discussion_v2']:
    st.markdown("### 📝 會議記錄")
    for entry in st.session_state['current_discussion_v2']:
        st.write(f"**{entry['speaker']}**: {entry['content']}")
        st.divider()