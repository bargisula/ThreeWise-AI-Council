# AI三賢會 (ThreeWise AI Council) - 多視角AI專家討論平台
# 讓三個不同角色的LLM進行深度對話，獲得更全面的問題分析

import streamlit as st
import json
from datetime import datetime
from utils.env_validator import validate_env_keys
from llm_agents.anthropic_agent import AnthropicAgent
from llm_agents.gemini_agent import GeminiAgent
from llm_agents.groq_agent import GroqAgent

# 驗證環境變數
validate_env_keys()

def get_agents(anthropic_model, gemini_model, groq_model):
    """創建並返回三個LLM代理"""
    return [
        ("🧠 批判思考專家 (Claude)", AnthropicAgent(model=anthropic_model, role="批判性思考者")),
        ("🔧 優化改進專家 (Gemini)", GeminiAgent(model=gemini_model, role="改進優化者")),
        ("💡 創新探索專家 (Groq)", GroqAgent(model=groq_model, role="探索創新者"))
    ]

def run_discussion(initial_prompt, rounds=2, anthropic_model="claude-3-haiku-20240307", gemini_model="gemini-1.5-flash", groq_model="llama3-8b-8192"):
    """執行多輪討論"""
    agents = get_agents(anthropic_model, gemini_model, groq_model)
    
    # 初始化會話狀態
    if 'current_discussion' not in st.session_state:
        st.session_state['current_discussion'] = []
    if 'all_discussions' not in st.session_state:
        st.session_state['all_discussions'] = []
    
    # 清空當前討論記錄
    st.session_state['current_discussion'] = []
    
    # 記錄初始問題
    st.session_state['current_discussion'].append({
        "speaker": "用戶",
        "content": initial_prompt,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    
    context = initial_prompt
    
    try:
        for round_num in range(rounds):
            st.markdown(f"### 🎯 第 {round_num + 1} 輪會議討論")
            st.markdown("*專家們正在深入分析您的問題...*")
            
            for name, agent in agents:
                with st.spinner(f"⏳ {name} 正在思考中..."):
                    try:
                        # 為每個代理準備特定的context
                        if round_num == 0:
                            # 第一輪：直接使用原始問題，強調中文回復
                            agent_context = f"""請務必用繁體中文回應。你是{agent.role}，請針對以下問題進行分析討論：

{initial_prompt}

重要：請確保你的回答完全使用繁體中文，並體現你作為{agent.role}的專業特色。"""
                        else:
                            # 後續輪次：使用累積的討論內容
                            recent_discussions = "\n".join([
                                f"{entry['speaker']}: {entry['content']}" 
                                for entry in st.session_state['current_discussion'][-6:]  # 只取最近6條記錄避免太長
                            ])
                            agent_context = f"""請務必用繁體中文回應。基於前面的討論內容，請從你作為{agent.role}的專業角度繼續深入分析：

{recent_discussions}

重要：請確保你的回答完全使用繁體中文。"""
                        
                        response = agent.generate(agent_context)
                        
                        # 美化顯示回覆
                        with st.container():
                            st.markdown(f"#### {name}")
                            # 使用引用框架來美化顯示
                            st.markdown(f"> {response}")
                        
                        # 記錄到會話狀態
                        st.session_state['current_discussion'].append({
                            "speaker": name,
                            "content": response,
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "round": round_num + 1
                        })
                        
                        # 更新context為最新回應（供下一個代理參考）
                        context = response
                        
                    except Exception as e:
                        st.error(f"❌ {name} 回應時發生錯誤: {str(e)}")
                        continue
            
            # 輪次結束分隔線
            if round_num < rounds - 1:
                st.markdown("---")
                st.markdown(f"*第 {round_num + 1} 輪討論完畢，準備進入下一輪...*")
            
    except Exception as e:
        st.error(f"❌ 會議討論過程中發生錯誤: {str(e)}")
    
    # 將當前討論加入歷史記錄
    discussion_summary = {
        "topic": initial_prompt[:100] + "..." if len(initial_prompt) > 100 else initial_prompt,
        "start_time": st.session_state['current_discussion'][0]['timestamp'],
        "messages": st.session_state['current_discussion'].copy()
    }
    st.session_state['all_discussions'].append(discussion_summary)
    
    st.success("🎉 三賢會議圓滿結束！各位專家的智慧已匯聚完畢。")
    
    # 會議總結
    st.markdown("### 📝 會議總結")
    expert_count = len([entry for entry in st.session_state['current_discussion'] if entry['speaker'] != '用戶'])
    st.info(f"✨ 本次會議共有 {expert_count} 位專家發言，歷經 {rounds} 輪深度討論")

# Streamlit 介面
st.set_page_config(page_title="AI三賢會 | ThreeWise AI Council", page_icon="🧠", layout="wide")

# 標題區域
col_title1, col_title2 = st.columns([3, 1])
with col_title1:
    st.title("🧠 AI三賢會")
    st.caption("*ThreeWise AI Council* - 多視角AI專家討論平台")
with col_title2:
    st.markdown("### 🎯 v1.0")
    st.markdown("*三智匯聚，慧見問題*")

st.write("---")
st.write("🤖 **三位AI專家** | 🔄 **多輪深度討論** | 💾 **完整記錄保存** | 📤 **一鍵匯出分享**")

# 側邊欄設置
with st.sidebar:
    st.markdown("## ⚙️ 會議設置")
    
    st.markdown("### 🤖 選擇AI專家陣容")
    
    # 模型選擇
    anthropic_model = st.selectbox(
        "🧠 批判思考專家 (Claude)：",
        ["claude-3-haiku-20240307"],
        index=0,
        help="負責深度分析和批判性思考"
    )
    
    gemini_model = st.selectbox(
        "🔧 優化改進專家 (Gemini)：",
        ["gemini-1.5-flash"],
        index=0,
        help="專注於優化和實用建議"
    )
    
    groq_model = st.selectbox(
        "💡 創新探索專家 (Groq)：",
        ["llama3-8b-8192", "llama3-70b-8192"],
        index=0,
        help="提供創新想法和不同觀點"
    )
    
    st.markdown("### 🔄 討論設置")
    # 討論輪數
    rounds = st.slider("討論輪數：", min_value=1, max_value=5, value=2, 
                      help="更多輪數 = 更深入的討論分析")
    
    st.markdown("---")
    st.markdown("### 🎭 專家角色說明")
    st.markdown("""
    **🧠 批判思考專家**  
    深度質疑、理性分析
    
    **🔧 優化改進專家**  
    實用建議、效率提升
    
    **💡 創新探索專家**  
    突破思維、創意發想
    """)

# 主要內容區域
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 💭 提出你的問題")
    st.write("輸入任何你想探討的問題，三位AI專家將為你提供不同視角的深入分析")
    
    # 輸入框
    user_input = st.text_area(
        "問題描述：", 
        height=120, 
        placeholder="例如：如何提升團隊創新能力？\n例如：AI技術對教育行業的影響？\n例如：如何平衡工作與生活？"
    )
    
    # 啟動按鈕
    if st.button("🚀 召開三賢會議", type="primary", use_container_width=True):
        if user_input.strip():
            st.info("🎭 **會議開始** - 三位專家正在準備發言...")
            run_discussion(
                user_input.strip(), 
                rounds=rounds, 
                anthropic_model=anthropic_model, 
                gemini_model=gemini_model, 
                groq_model=groq_model
            )
        else:
            st.warning("⚠️ 請先描述你的問題或想法")

with col2:
    st.header("💾 討論記錄")
    
    # 顯示當前討論
    if 'current_discussion' in st.session_state and st.session_state['current_discussion']:
        with st.expander("📝 當前討論", expanded=True):
            for entry in st.session_state['current_discussion']:
                st.write(f"**{entry['speaker']}** ({entry['timestamp']}):")
                st.write(entry['content'])
                st.divider()
    
    # 歷史討論列表
    if 'all_discussions' in st.session_state and st.session_state['all_discussions']:
        st.subheader("📚 歷史討論")
        
        for i, discussion in enumerate(reversed(st.session_state['all_discussions'])):
            with st.expander(f"討論 {len(st.session_state['all_discussions']) - i}: {discussion['topic']}", expanded=False):
                st.write(f"開始時間: {discussion['start_time']}")
                
                for entry in discussion['messages']:
                    st.write(f"**{entry['speaker']}**:")
                    st.write(entry['content'])
                    st.write("---")
                
                # 匯出按鈕
                if st.button(f"📥 匯出討論 {len(st.session_state['all_discussions']) - i}", key=f"export_{i}"):
                    discussion_text = f"討論主題: {discussion['topic']}\n"
                    discussion_text += f"開始時間: {discussion['start_time']}\n\n"
                    
                    for entry in discussion['messages']:
                        discussion_text += f"{entry['speaker']} ({entry.get('timestamp', '')}):\n"
                        discussion_text += f"{entry['content']}\n\n"
                    
                    st.download_button(
                        label="下載為 TXT 文件",
                        data=discussion_text,
                        file_name=f"discussion_{discussion['start_time'].replace(':', '-').replace(' ', '_')}.txt",
                        mime="text/plain",
                        key=f"download_{i}"
                    )
        
        # 清空歷史記錄
        if st.button("🗑️ 清空所有歷史記錄", type="secondary"):
            st.session_state['all_discussions'] = []
            st.session_state['current_discussion'] = []
            st.success("歷史記錄已清空")
            st.rerun()