# AI三賢會 快速部署腳本
# Quick Setup Script for ThreeWise AI Council

import os
import subprocess
import sys
from pathlib import Path

def check_python_version():
    """檢查 Python 版本"""
    if sys.version_info < (3, 8):
        print("❌ 需要 Python 3.8 或更高版本")
        print(f"當前版本: {sys.version}")
        return False
    print(f"✅ Python 版本檢查通過: {sys.version_info.major}.{sys.version_info.minor}")
    return True

def create_virtual_environment():
    """創建虛擬環境"""
    print("\n🔧 創建虛擬環境...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ 虛擬環境創建成功")
        return True
    except subprocess.CalledProcessError:
        print("❌ 虛擬環境創建失敗")
        return False

def install_requirements():
    """安裝依賴包"""
    print("\n📦 安裝依賴包...")
    
    # 確定虛擬環境中的 pip 路徑
    if os.name == 'nt':  # Windows
        pip_path = os.path.join("venv", "Scripts", "pip")
    else:  # Unix/Linux/Mac
        pip_path = os.path.join("venv", "bin", "pip")
    
    requirements = [
        "streamlit>=1.28.0",
        "anthropic>=0.3.0", 
        "google-generativeai>=0.3.0",
        "groq>=0.4.0",
        "python-dotenv>=1.0.0"
    ]
    
    try:
        for package in requirements:
            print(f"📥 安裝 {package}...")
            subprocess.run([pip_path, "install", package], check=True, capture_output=True)
        print("✅ 所有依賴包安裝成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依賴包安裝失敗: {e}")
        return False

def create_env_template():
    """創建 .env 模板文件"""
    print("\n📝 創建 API 金鑰配置文件...")
    
    env_template = """# AI三賢會 API 金鑰配置文件
# ThreeWise AI Council API Keys Configuration

# Anthropic Claude API 金鑰
# 獲取地址: https://console.anthropic.com/
ANTHROPIC_API_KEY=sk-your-anthropic-key-here

# Google Gemini API 金鑰  
# 獲取地址: https://ai.google.dev/
GEMINI_API_KEY=AIza-your-gemini-key-here

# Groq API 金鑰
# 獲取地址: https://console.groq.com/
GROQ_API_KEY=gsk_your-groq-key-here

# 配置說明:
# 1. 將上面的占位符替換為你的真實 API 金鑰
# 2. 確保金鑰格式正確（注意前綴）
# 3. 不要分享這個文件，已加入 .gitignore
"""
    
    with open(".env.template", "w", encoding="utf-8") as f:
        f.write(env_template)
    print("✅ .env.template 已創建")
    
    if not os.path.exists(".env"):
        with open(".env", "w", encoding="utf-8") as f:
            f.write(env_template)
        print("✅ .env 已創建（請填入你的 API 金鑰）")
    else:
        print("⚠️ .env 已存在，跳過創建")

def create_startup_script():
    """創建啟動腳本"""
    print("\n🚀 創建啟動腳本...")
    
    if os.name == 'nt':  # Windows
        startup_script = """@echo off
echo.
echo ========================================
echo   🧠 AI三賢會 啟動中...
echo   ThreeWise AI Council Starting...
echo ========================================
echo.

REM 激活虛擬環境
call venv\\Scripts\\activate

REM 檢查 API 金鑰
echo 🔑 檢查 API 金鑰配置...
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('✅ 環境配置已載入')"

REM 啟動應用
echo 🚀 啟動 AI三賢會...
echo.
echo 🌐 應用將在瀏覽器中自動打開
echo 📱 如未自動打開，請手動訪問顯示的網址
echo.
streamlit run app.py

pause
"""
        with open("start.bat", "w", encoding="utf-8") as f:
            f.write(startup_script)
        print("✅ start.bat 啟動腳本已創建")
        
    else:  # Unix/Linux/Mac
        startup_script = """#!/bin/bash

echo ""
echo "========================================"
echo "   🧠 AI三賢會 啟動中..."
echo "   ThreeWise AI Council Starting..."
echo "========================================"
echo ""

# 激活虛擬環境
source venv/bin/activate

# 檢查 API 金鑰
echo "🔑 檢查 API 金鑰配置..."
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('✅ 環境配置已載入')"

# 啟動應用
echo "🚀 啟動 AI三賢會..."
echo ""
echo "🌐 應用將在瀏覽器中自動打開"
echo "📱 如未自動打開，請手動訪問顯示的網址"
echo ""
streamlit run app.py
"""
        with open("start.sh", "w", encoding="utf-8") as f:
            f.write(startup_script)
        os.chmod("start.sh", 0o755)  # 使腳本可執行
        print("✅ start.sh 啟動腳本已創建")

def create_project_structure():
    """創建專案目錄結構"""
    print("\n📁 創建專案目錄結構...")
    
    directories = [
        "utils",
        "llm_agents",
        "docs",
        "examples"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"📂 {directory}/ 已創建")
    
    # 創建 __init__.py 文件
    for directory in ["utils", "llm_agents"]:
        init_file = Path(directory) / "__init__.py"
        if not init_file.exists():
            init_file.write_text("# AI三賢會模塊\n")
    
    print("✅ 專案結構創建完成")

def create_example_questions():
    """創建示例問題文件"""
    print("\n📚 創建示例問題...")
    
    examples = """# AI三賢會 示例問題集
# ThreeWise AI Council Example Questions

## 🏢 商業策略類
- 如何在競爭激烈的市場中建立品牌差異化優勢？
- 小公司如何與大企業競爭並獲得市場份額？
- 如何制定有效的數位轉型策略？

## 💡 創新發展類  
- 如何在組織中建立創新文化？
- 人工智能如何改變傳統教育模式？
- 遠程工作如何影響團隊協作效率？

## 🎯 個人成長類
- 如何在快速變化的職場中保持競爭力？
- 如何平衡工作效率與生活品質？
- 領導者如何提升團隊的執行力？

## 🌍 社會議題類
- 科技發展如何解決環境問題？
- 如何縮小數位鴻溝促進社會公平？
- 老齡化社會帶來哪些機遇和挑戰？

## 🔬 技術探討類
- 量子計算對現有技術體系的影響？
- 區塊鏈技術的實際應用場景分析
- 人工智能倫理問題如何解決？

使用建議：
1. 選擇你感興趣的領域問題
2. 可以組合多個問題進行討論  
3. 根據專家建議進行深度追問
4. 記錄有價值的觀點和建議
"""
    
    with open("examples/sample_questions.md", "w", encoding="utf-8") as f:
        f.write(examples)
    print("✅ 示例問題文件已創建")

def main():
    """主安裝流程"""
    print("🎯 AI三賢會 (ThreeWise AI Council) 快速部署工具")
    print("=" * 60)
    print("📋 準備為你自動安裝和配置所有必要組件...")
    print()
    
    # 檢查 Python 版本
    if not check_python_version():
        return
    
    # 創建專案結構
    create_project_structure()
    
    # 創建虛擬環境
    if not create_virtual_environment():
        return
    
    # 安裝依賴
    if not install_requirements():
        return
    
    # 創建配置文件
    create_env_template()
    
    # 創建啟動腳本
    create_startup_script()
    
    # 創建示例
    create_example_questions()
    
    print("\n" + "=" * 60)
    print("🎉 AI三賢會 部署完成！")
    print()
    print("📋 接下來的步驟:")
    print("1. 📝 編輯 .env 文件，填入你的 API 金鑰")
    print("2. 🚀 運行啟動腳本:")
    if os.name == 'nt':
        print("   Windows: 雙擊 start.bat 或運行 'start.bat'")
    else:
        print("   Unix/Linux/Mac: 運行 './start.sh'")
    print("3. 🌐 在瀏覽器中訪問顯示的網址")
    print()
    print("🔗 API 金鑰獲取地址:")
    print("   • Anthropic: https://console.anthropic.com/")
    print("   • Google Gemini: https://ai.google.dev/")
    print("   • Groq: https://console.groq.com/")
    print()
    print("📚 查看 examples/sample_questions.md 獲取示例問題")
    print("🎊 享受你的AI三賢會議體驗！")

if __name__ == "__main__":
    main()