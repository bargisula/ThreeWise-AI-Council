# AI三賢會 一鍵安全上傳工具 (修復版)
import os
import subprocess
from datetime import datetime

def run_command(command, description):
    """執行命令並顯示結果"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} 成功")
            return True
        else:
            print(f"❌ {description} 失敗: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description} 錯誤: {e}")
        return False

def create_gitignore():
    """創建安全的 .gitignore"""
    gitignore_content = '''# API 金鑰和環境變數 (重要!)
.env
.env.*
*.key
api_keys.json
secrets.json
credentials.json

# Python
__pycache__/
*.pyc
venv/
env/
.pytest_cache/

# IDE
.vscode/
.idea/
*.swp

# Streamlit
.streamlit/

# 系統文件
.DS_Store
Thumbs.db

# 日誌
*.log
logs/

# 暫存
*.tmp
*.temp
*.bak
'''
    
    with open('.gitignore', 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    print("✅ .gitignore 已創建")

def create_readme():
    """創建 README"""
    readme_content = '''# 🧠 AI三賢會 (ThreeWise AI Council)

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
'''
    
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_content)
    print("✅ README.md 已創建")

def create_env_template():
    """創建 .env 模板"""
    env_template = '''# AI三賢會 API 金鑰配置
# 請填入你的真實 API 金鑰

# Anthropic Claude API 金鑰
ANTHROPIC_API_KEY=sk-請填入你的anthropic金鑰

# Google Gemini API 金鑰  
GEMINI_API_KEY=AIza請填入你的gemini金鑰

# Groq API 金鑰
GROQ_API_KEY=gsk_請填入你的groq金鑰
'''
    
    with open('.env.template', 'w', encoding='utf-8') as f:
        f.write(env_template)
    print("✅ .env.template 已創建")

def main():
    """主上傳流程"""
    print("🚀 AI三賢會 一鍵上傳工具")
    print("="*40)
    
    github_username = "bargisula"
    repo_name = "ThreeWise-AI-Council"
    
    print(f"📋 目標: https://github.com/{github_username}/{repo_name}")
    
    # 創建文件
    create_gitignore()
    create_env_template() 
    create_readme()
    
    # Git 操作
    if not os.path.exists('.git'):
        run_command('git init', '初始化 Git')
    
    run_command('git add .', '添加文件')
    
    commit_msg = "🎉 AI三賢會首次提交 - 多視角AI專家討論平台"
    run_command(f'git commit -m "{commit_msg}"', '提交')
    
    remote_url = f"https://github.com/{github_username}/{repo_name}.git"
    run_command(f'git remote add origin {remote_url}', '設置遠程')
    run_command('git branch -M main', '設置主分支')
    
    if run_command('git push -u origin main', '推送到 GitHub'):
        print("\n🎉 上傳成功！")
        print(f"🌐 查看: https://github.com/{github_username}/{repo_name}")
    else:
        print("❌ 上傳失敗")

if __name__ == "__main__":
    main()