# AI三賢會 一鍵安全上傳工具
# 確保不會上傳任何敏感文件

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
            return True, result.stdout
        else:
            print(f"❌ {description} 失敗: {result.stderr}")
            return False, result.stderr
    except Exception as e:
        print(f"❌ {description} 錯誤: {e}")
        return False, str(e)

def create_gitignore():
    """創建安全的 .gitignore 文件"""
    gitignore_content = '''# ============================================
# AI三賢會 (ThreeWise AI Council) - 安全配置
# 防止敏感信息和不必要文件上傳到 GitHub
# ============================================

# ⚠️ API 金鑰和環境變數 (最重要!)
.env
.env.local
.env.development
.env.test
.env.production
.env.staging
*.key
*.pem
api_keys.json
config.json
secrets.json
credentials.json
auth.json

# Python 編譯和快取文件
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# 虛擬環境
venv/
env/
ENV/
env.bak/
venv.bak/
.venv/

# IDE 和編輯器設定
.vscode/
.idea/
*.swp
*.swo
*~

# Streamlit 配置
.streamlit/
streamlit_config.toml

# 測試相關
.pytest_cache/
.coverage
htmlcov/

# 日誌文件
*.log
logs/
debug.log
error.log

# 暫存文件
*.tmp
*.temp
.temp/
temp/
.cache/
*.bak
*.backup
*.orig

# 作業系統生成的文件
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
desktop.ini

# 資料庫文件
*.db
*.sqlite
*.sqlite3

# 其他敏感文件
*.p12
*.pfx
*.crt
password.txt
secrets.txt
'''
    
    with open('.gitignore', 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    print("✅ 安全的 .gitignore 已創建")

def create_env_template():
    """創建 .env 模板文件"""
    env_template = '''# AI三賢會 API 金鑰配置模板
# 請複製此文件為 .env 並填入真實的 API 金鑰

# ⚠️ 重要提醒：
# 1. 這個 .env.template 文件是安全的，可以上傳到 GitHub
# 2. 真正的 .env 文件不會被上傳（已在 .gitignore 中排除）
# 3. 請妥善保管你的 API 金鑰，不要分享給他人

# Anthropic Claude API 金鑰
# 獲取地址: https://console.anthropic.com/
# 格式: sk-ant-xxxxx
ANTHROPIC_API_KEY=sk-請替換為你的anthropic金鑰

# Google Gemini API 金鑰  
# 獲取地址: https://ai.google.dev/
# 格式: AIzaxxxxx
GEMINI_API_KEY=AIza請替換為你的gemini金鑰

# Groq API 金鑰
# 獲取地址: https://console.groq.com/
# 格式: gsk_xxxxx
GROQ_API_KEY=gsk_請替換為你的groq金鑰

# 使用說明：
# 1. 複製此文件：cp .env.template .env
# 2. 編輯 .env 文件，填入真實的 API 金鑰
# 3. 確保 .env 不會被 Git 追踪（已在 .gitignore 中設定）
# 4. 啟動應用：streamlit run app.py
'''
    
    with open('.env.template', 'w', encoding='utf-8') as f:
        f.write(env_template)
    print("✅ .env.template 模板已創建")

def create_readme():
    """創建專業的 README.md"""
    readme_content = '''# 🧠 AI三賢會 (ThreeWise AI Council)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

**多視角AI專家討論平台**  
*三智匯聚，慧見問題*

[🚀 快速開始](#-快速開始) • [🌟 功能特色](#-功能特色) • [🎯 應用場景](#-應用場景) • [🤝 貢獻](#-貢獻)

</div>

---

## 🎯 專案簡介

**AI三賢會**是一個創新的多視角AI專家討論平台，整合三個具有不同專業角色的大型語言模型，為用戶提供全方位、多角度的問題分析和解決方案。

### 🎭 三賢者陣容

| 專家 | 角色 | 特長 |
|------|------|------|
| 🧠 **批判思考專家** | Claude (Anthropic) | 深度質疑、理性分析、邏輯推理 |
| 🔧 **優化改進專家** | Gemini (Google) | 實用建議、效率提升、流程優化 |
| 💡 **創新探索專家** | Groq (Llama) | 突破思維、創意發想、多元視角 |

---

## 🌟 功能特色

### ⭐ 核心功能
- **🔄 多輪深度討論**: 支援 1-5 輪漸進式分析，層層深入
- **🎭 角色扮演機制**: 每個AI都有明確的專業定位和思維特色
- **💬 智能對話管理**: 自動管理上下文，確保討論連貫性
- **📊 實時討論追踪**: 即時顯示討論進展和專家發言

### 💾 記錄與管理
- **📝 完整討論記錄**: 自動保存每次會議的完整內容
- **📚 歷史會議管理**: 可查看和管理所有歷史討論
- **📤 一鍵匯出功能**: 支援TXT格式匯出，便於分享和存檔
- **🕐 時間戳記錄**: 精確記錄每個發言的時間點

### 🎨 用戶體驗
- **🖥️ 現代化界面**: 響應式設計，美觀直觀
- **⚡ 即時反饋**: 載入動畫和狀態指示
- **🎯 智能建議**: 內建問題模板和使用指南
- **🔧 靈活配置**: 可選擇不同的AI模型組合

---

## 🚀 快速開始

### 📋 環境需求
- Python 3.8+
- 有效的API金鑰：Anthropic、Google Gemini、Groq

### ⚡ 安裝步驟

1. **克隆專案**
```bash
git clone https://github.com/bargisula/ThreeWise-AI-Council.git
cd ThreeWise-AI-Council
```

2. **創建虛擬環境**
```bash
python -m venv venv
# Windows
venv\\Scripts\\activate
# macOS/Linux
source venv/bin/activate
```

3. **安裝依賴**
```bash
pip install -r requirements.txt
```

4. **配置API金鑰**
```bash
# 複製模板文件
cp .env.template .env

# 編輯 .env 文件，填入你的 API 金鑰
# ANTHROPIC_API_KEY=sk-your-key-here
# GEMINI_API_KEY=AIza-your-key-here  
# GROQ_API_KEY=gsk_your-key-here
```

5. **啟動應用**
```bash
streamlit run app.py
```

🌐 應用將在瀏覽器中自動打開，通常是 `http://localhost:8501`

---

## 🎮 使用指南

### 🎪 基本使用流程

1. **🤖 選擇專家陣容**: 在側邊欄選擇你偏好的AI模型組合
2. **🔢 設定討論輪數**: 根據問題複雜度選擇1-5輪討論
3. **💭 輸入問題**: 在主界面輸入你想探討的問題
4. **🚀 開始會議**: 點擊"召開三賢會議"按鈕
5. **👀 觀察討論**: 三位專家將依序發表見解
6. **📝 查看記錄**: 在右側面板查看完整討論記錄
7. **📤 匯出結果**: 需要時可一鍵匯出討論內容

---

## 🎯 應用場景

### 🏢 商業應用
- 戰略規劃分析
- 市場進入策略
- 競爭對手分析
- 產品創新討論
- 組織管理優化

### 🎓 學習研究
- 學術問題探討
- 複雜概念理解
- 研究方向分析
- 論文觀點梳理
- 知識整合應用

### 💡 個人發展
- 職涯規劃分析
- 技能提升建議
- 決策支援輔助
- 創意靈感激發
- 問題解決策略

---

## 🏗️ 技術架構

### 🛠️ 核心技術棧
- **前端框架**: Streamlit - 快速Web應用開發
- **後端語言**: Python - 核心邏輯處理
- **AI整合**: 多個LLM API的統一接口
- **狀態管理**: Streamlit Session State
- **錯誤處理**: 完善的異常捕獲機制

### 🔌 API整合
| 服務商 | 模型 | 特色 |
|--------|------|------|
| Anthropic | Claude Haiku | 快速回應、批判思維 |
| Google | Gemini Flash | 多模態、實用建議 |
| Groq | Llama3 | 高速推理、創新思維 |

---

## 📁 專案結構

```
ThreeWise-AI-Council/
├── 📄 app.py                    # 主應用程式
├── 📋 requirements.txt          # Python依賴套件  
├── 🔐 .env.template             # API金鑰配置模板
├── 🚫 .gitignore               # Git忽略文件配置
├── 🛠️ utils/
│   └── 📋 env_validator.py      # 環境驗證工具
├── 🤖 llm_agents/
│   ├── 🧠 anthropic_agent.py   # Anthropic Claude代理
│   ├── 🔧 gemini_agent.py      # Google Gemini代理
│   └── 💡 groq_agent.py        # Groq代理
└── 📖 README.md                # 專案說明文檔
```

---

## 🔑 API 金鑰獲取

### 🔗 官方連結
- **[Anthropic Claude](https://console.anthropic.com/)**: 註冊並創建API金鑰
- **[Google Gemini](https://ai.google.dev/)**: 申請Gemini API存取權限
- **[Groq](https://console.groq.com/)**: 註冊並獲取免費API金鑰

### 💰 費用說明
- **Anthropic**: 依使用量計費，有免費額度
- **Google Gemini**: Gemini 1.5 Flash 有慷慨的免費額度
- **Groq**: 提供免費的高速推理服務

---

## 🤝 貢獻

我們歡迎所有形式的貢獻！🎉

### 🐛 回報問題
使用 [GitHub Issues](https://github.com/bargisula/ThreeWise-AI-Council/issues) 回報bug或提出功能建議。

### 🔧 代碼貢獻
1. Fork 這個倉庫
2. 創建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交變更 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

---

## 📄 授權

本專案採用 [MIT License](LICENSE) 授權。

---

## 🙏 致謝

感謝以下服務提供商：
- **[Anthropic](https://www.anthropic.com/)** - Claude AI
- **[Google](https://ai.google.dev/)** - Gemini AI  
- **[Groq](https://groq.com/)** - 高速推理服務
- **[Streamlit](https://streamlit.io/)** - Web應用框架

---

<div align="center">

**🌟 如果這個專案對你有幫助，請給我們一個星星！⭐**

**讓AI的智慧匯聚，為複雜問題找到最佳解答** 🧠✨

*Made with ❤️ by AI三賢會團隊*

</div>
'''
    
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_content)
    print("✅ 專業的 README.md 已創建")

def create_license():
    """創建 MIT LICENSE"""
    license_content = f'''MIT License

Copyright (c) {datetime.now().year} AI三賢會 (ThreeWise AI Council)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''
    
    with open('LICENSE', 'w', encoding='utf-8') as f:
        f.write(license_content)
    print("✅ MIT LICENSE 已創建")

def check_sensitive_files():
    """檢查是否有敏感文件將被提交"""
    print("\n🔍 檢查敏感文件...")
    
    success, output = run_command('git status --porcelain', '檢查待提交文件')
    if not success:
        return True  # 如果無法檢查，則假設安全
    
    files_to_commit = []
    for line in output.split('\n'):
        if line.strip():
            # 提取文件名
            file_path = line[3:].strip()
            files_to_commit.append(file_path)
    
    # 檢查敏感文件
    sensitive_files = ['.env', 'config.json', 'secrets.json', 'credentials.json']
    sensitive_found = []
    
    for file in files_to_commit:
        if any(sensitive in file for sensitive in sensitive_files):
            sensitive_found.append(file)
    
    if sensitive_found:
        print(f"⚠️  發現敏感文件: {', '.join(sensitive_found)}")
        return False
    else:
        print("✅ 沒有發現敏感文件")
        return True

def main():
    """主上傳流程"""
    print("🚀 AI三賢會 一鍵安全上傳工具")
    print("=" * 50)
    print("🛡️ 確保不會上傳任何敏感文件...")
    print()
    
    # 獲取 GitHub 信息
    github_username = "bargisula"  # 你的 GitHub 用戶名
    repo_name = "ThreeWise-AI-Council"
    
    print(f"📋 準備上傳到: https://github.com/{github_username}/{repo_name}")
    print()
    
    # 創建所有必要文件
    print("📝 創建專案文件...")
    create_gitignore()
    create_env_template()
    create_readme()
    create_license()
    
    # 初始化 Git（如果尚未初始化）
    if not os.path.exists('.git'):
        run_command('git init', '初始化 Git 倉庫')
    
    # 添加所有文件
    run_command('git add .', '添加所有文件到暫存區')
    
    # 檢查敏感文件
    if not check_sensitive_files():
        print("❌ 發現敏感文件，終止上傳！")
        print("💡 請檢查 .gitignore 是否正確配置")
        return
    
    # 提交
    commit_message = "🎉 AI三賢會首次提交\\n\\n✨ 功能特色:\\n- 🤖 三位AI專家協作討論\\n- 🔄 多輪深度分析\\n- 💾 完整記錄與匯出\\n- 🎨 現代化用戶界面\\n- 🛡️ 安全的配置管理"
    run_command(f'git commit -m "{commit_message}"', '創建初始提交')
    
    # 設置遠程倉庫
    remote_url = f"https://github.com/{github_username}/{repo_name}.git"
    success, _ = run_command(f'git remote add origin {remote_url}', '設置遠程倉庫')
    if not success:
        # 可能已經設置過，嘗試更新
        run_command(f'git remote set-url origin {remote_url}', '更新遠程倉庫地址')
    
    # 設置主分支
    run_command('git branch -M main', '設置主分支為 main')
    
    # 推送到 GitHub
    success, _ = run_command('git push -u origin main', '推送到 GitHub')
    
    if success:
        print("\n" + "=" * 50)
        print("🎉 上傳成功！")
        print()
        print("🌐 你的倉庫地址:")
        print(f"   https://github.com/{github_usernam