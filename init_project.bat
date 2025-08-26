@echo off
REM === 建立資料夾結構 ===
mkdir streamlit_ui
mkdir llm_agents
mkdir discussion_engine
mkdir utils

REM === 建立主程式與需求檔 ===
echo # Entry point > main.py
echo streamlit > requirements.txt
echo openai >> requirements.txt
echo google-generativeai >> requirements.txt
echo groq >> requirements.txt
echo python-dotenv >> requirements.txt

REM === 建立虛擬環境並啟動 ===
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt

echo 專案初始化完成，虛擬環境已啟動。
pause
