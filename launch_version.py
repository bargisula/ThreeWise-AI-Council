# 檔案路徑：multiLLM/launch_version.py
# AI三賢會版本啟動器 - 可以選擇 1.0 或 2.0 版本

import subprocess
import os
import shutil

def launch_v1():
    """啟動 1.0 版本"""
    print("🚀 準備啟動 AI三賢會 1.0 版本...")
    
    if os.path.exists('versions/v1.0/app_v1.py'):
        print("📂 使用備份的 1.0 版本")
        subprocess.run("streamlit run versions/v1.0/app_v1.py", shell=True)
    else:
        print("❌ 找不到 1.0 版本備份")
        print("💡 請先運行: python upgrade_to_v2.py")

def launch_v2():
    """啟動 2.0 版本"""
    print("🚀 啟動 AI三賢會 2.0 版本...")
    subprocess.run("streamlit run app.py", shell=True)

def main():
    print("🧠 AI三賢會版本選擇器")
    print("="*40)
    print("選擇要啟動的版本：")
    print()
    print("1. 🥇 AI三賢會 1.0 (經典版)")
    print("   - 固定三角色：批判+優化+創新")
    print("   - 獨立回應模式")
    print("   - 穩定可靠")
    print()
    print("2. 🚀 AI三賢會 2.0 (動態角色版)")
    print("   - 6種專業場景")
    print("   - 累積對話機制") 
    print("   - 自定義角色")
    print()
    print("3. 🚪 退出")
    print()
    
    while True:
        choice = input("請選擇 (1/2/3): ").strip()
        
        if choice == "1":
            launch_v1()
            break
        elif choice == "2":  
            launch_v2()
            break
        elif choice == "3":
            print("👋 再見！")
            break
        else:
            print("❌ 請輸入 1, 2, 或 3")

if __name__ == "__main__":
    main()