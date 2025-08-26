# 🧠 AI三賢會 (ThreeWise AI Council)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**多視角AI專家討論平台 - 三智匯聚，慧見問題**

## 🎯 專案簡介

AI三賢會是一個創新的多視角AI專家討論平台，整合三個不同角色的大型語言模型：

- 🧠 **批判思考專家 (Claude)**: 深度分析、理性質疑
- 🔧 **優化改進專家 (Gemini)**: 實用建議、效率提升  
- 💡 **創新探索專家 (Groq)**: 突破思維、創意發想

## ✨ 核心特色

- 🔄 **多輪深度討論**: 支援1-5輪漸進式分析
- 🎭 **角色扮演機制**: 每個AI都有專業定位
- 💾 **完整記錄系統**: 實時保存、一鍵匯出
- 🎨 **現代化界面**: 直觀操作、美觀呈現

## 🚀 快速開始

### 環境需求
- Python 3.8+
- API 金鑰：Anthropic、Google Gemini、Groq

### 安裝步驟

1. **克隆專案**
```bash
git clone https://github.com/bargisula/ThreeWise-AI-Council.git
cd ThreeWise-AI-Council
```

2. **安裝依賴**
```bash
pip install -r requirements.txt
```

3. **設置API金鑰**
```bash
# 複製模板
cp .env.template .env

# 編輯 .env 文件，填入你的 API 金鑰
```

4. **啟動應用**
```bash
streamlit run app.py
```

## 🎮 使用方式

1. 選擇AI專家陣容和討論輪數
2. 輸入你想探討的問題
3. 點擊"召開三賢會議"
4. 觀看三位專家的精彩對話
5. 查看完整記錄並可匯出結果

## 🎯 應用場景

- **商業決策**: 戰略規劃、市場分析
- **創意發想**: 產品創新、問題解決
- **學習研究**: 概念理解、多角度探討
- **個人成長**: 職涯規劃、技能提升

## 📁 專案結構

```
ThreeWise-AI-Council/
├── app.py                    # 主應用程式
├── requirements.txt          # 依賴套件
├── .env.template            # API金鑰模板
├── utils/
│   └── env_validator.py      # 環境驗證
└── llm_agents/
    ├── anthropic_agent.py    # Claude 代理
    ├── gemini_agent.py       # Gemini 代理
    └── groq_agent.py         # Groq 代理
```

## 🔑 API 金鑰獲取

- **[Anthropic Claude](https://console.anthropic.com/)**
- **[Google Gemini](https://ai.google.dev/)**
- **[Groq](https://console.groq.com/)**

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📄 授權

本專案採用 MIT License 授權。

## 🙏 致謝

感謝 Anthropic、Google、Groq 提供優秀的AI服務。

---

**讓AI的智慧匯聚，為複雜問題找到最佳解答** 🌟
