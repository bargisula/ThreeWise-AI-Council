# 檔案路徑：multiLLM/upgrade_to_v2.py
# 功能：升級到 2.0 版本，同時備份 1.0 版本

import os
import shutil

def backup_v1():
    """備份 1.0 版本"""
    print("📦 備份 1.0 版本...")
    
    # 創建備份目錄
    os.makedirs('versions/v1.0', exist_ok=True)
    
    # 備份文件
    if os.path.exists('app.py'):
        shutil.copy2('app.py', 'versions/v1.0/app_v1.py')
        print("✅ app.py 已備份")
    
    print("✅ 1.0 版本備份完成")

def main():
    print("🚀 準備升級到 AI三賢會 2.0")
    print("="*40)
    
    backup_v1()
    
    print("\n📋 接下來請按順序替換以下文件:")
    print("1. app.py (用 AI三賢會 2.0 程式碼)")
    print("2. llm_agents/anthropic_agent.py (用增強版)")
    print("3. llm_agents/gemini_agent.py (用增強版)")  
    print("4. llm_agents/groq_agent.py (用增強版)")
    print("\n✅ 升級準備完成！")

if __name__ == "__main__":
    main()