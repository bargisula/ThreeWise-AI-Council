# 檔案路徑：multiLLM/upload_v2_to_github.py
# 上傳 AI三賢會 2.0 版本到 GitHub

import subprocess

def run_git_command(command, description):
    """執行 Git 命令"""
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

def main():
    print("📤 AI三賢會 2.0 GitHub 上傳")
    print("="*40)
    
    print("📋 準備上傳以下改動:")
    print("  ✅ 升級到 2.0 版本")
    print("  ✅ 動態角色系統") 
    print("  ✅ 累積對話機制")
    print("  ✅ 1.0 版本備份")
    print()
    
    # Git 操作
    run_git_command('git add .', '添加所有變更')
    
    commit_message = """🚀 升級到 AI三賢會 2.0

✨ 重大新功能:
- 🎭 動態角色系統 (程式開發/商業策略/創意設計/學術研究場景)
- 🔄 累積對話機制 (後續專家能看到完整討論歷史)
- 🎯 專業化工作流程
- 🔧 自定義角色功能

🔧 技術改進:
- 增強的 Agent 類別，支援角色描述
- 更好的中文回應控制
- 完整的版本管理系統
- 向後兼容 1.0 版本

📁 版本管理:
- 1.0 版本已備份到 versions/v1.0/
- 新增版本選擇器 launch_version.py
- 完整的升級文檔"""
    
    run_git_command(f'git commit -m "{commit_message}"', '提交 2.0 版本')
    
    # 創建版本標籤
    run_git_command('git tag -a v2.0.0 -m "AI三賢會 2.0 - 動態角色與累積對話"', '創建版本標籤')
    
    # 推送
    if run_git_command('git push origin main', '推送主分支'):
        run_git_command('git push origin v2.0.0', '推送版本標籤')
        
        print("\n🎉 2.0 版本上傳成功！")
        print("🌐 GitHub: https://github.com/bargisula/ThreeWise-AI-Council")
        print("📋 建議在 GitHub 上創建 Release 頁面")
    else:
        print("❌ 上傳失敗")

if __name__ == "__main__":
    main()