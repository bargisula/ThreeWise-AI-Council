# 檔案：test_apis.py
# 用於測試各個API的可用模型

import os
import anthropic
import google.generativeai as genai
import groq
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

def test_anthropic_models():
    """測試 Anthropic 模型"""
    print("🔍 測試 Anthropic 模型...")
    
    try:
        client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        
        # 常用的 Anthropic 模型列表
        models_to_test = [
            "claude-3-5-sonnet-20241022",
            "claude-3-5-sonnet-20240620", 
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307"
        ]
        
        working_models = []
        
        for model in models_to_test:
            try:
                response = client.messages.create(
                    model=model,
                    max_tokens=10,
                    messages=[{"role": "user", "content": "Hello"}]
                )
                print(f"  ✅ {model} - 可用")
                working_models.append(model)
            except Exception as e:
                print(f"  ❌ {model} - 錯誤: {str(e)}")
        
        return working_models
        
    except Exception as e:
        print(f"❌ Anthropic API 初始化失敗: {e}")
        return []

def test_gemini_models():
    """測試 Gemini 模型"""
    print("\n🔍 測試 Gemini 模型...")
    
    try:
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        
        models_to_test = [
            "gemini-1.5-flash",
            "gemini-1.5-pro",
            "gemini-pro"
        ]
        
        working_models = []
        
        for model_name in models_to_test:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content("Hello")
                print(f"  ✅ {model_name} - 可用")
                working_models.append(model_name)
            except Exception as e:
                print(f"  ❌ {model_name} - 錯誤: {str(e)}")
        
        return working_models
        
    except Exception as e:
        print(f"❌ Gemini API 初始化失敗: {e}")
        return []

def test_groq_models():
    """測試 Groq 模型"""
    print("\n🔍 測試 Groq 模型...")
    
    try:
        client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))
        
        models_to_test = [
            "mixtral-8x7b-32768",
            "llama3-8b-8192",
            "llama3-70b-8192",
            "llama2-70b-4096",
            "gemma-7b-it"
        ]
        
        working_models = []
        
        for model in models_to_test:
            try:
                response = client.chat.completions.create(
                    messages=[{"role": "user", "content": "Hello"}],
                    model=model,
                    max_tokens=5
                )
                print(f"  ✅ {model} - 可用")
                working_models.append(model)
            except Exception as e:
                print(f"  ❌ {model} - 錯誤: {str(e)}")
        
        return working_models
        
    except Exception as e:
        print(f"❌ Groq API 初始化失敗: {e}")
        return []

def generate_updated_config(anthropic_models, gemini_models, groq_models):
    """生成更新後的模型配置"""
    print("\n" + "="*50)
    print("📝 建議的模型配置:")
    print("="*50)
    
    print("Anthropic 可用模型:")
    for model in anthropic_models:
        print(f"  - {model}")
    
    print("\nGemini 可用模型:")
    for model in gemini_models:
        print(f"  - {model}")
    
    print("\nGroq 可用模型:")
    for model in groq_models:
        print(f"  - {model}")
    
    # 生成建議的selectbox選項
    if anthropic_models:
        print(f'\n建議的 Anthropic selectbox:')
        print(f'anthropic_model = st.selectbox("選擇 Anthropic 模型：", {anthropic_models})')
    
    if gemini_models:
        print(f'\n建議的 Gemini selectbox:')
        print(f'gemini_model = st.selectbox("選擇 Gemini 模型：", {gemini_models})')
    
    if groq_models:
        print(f'\n建議的 Groq selectbox:')
        print(f'groq_model = st.selectbox("選擇 Groq 模型：", {groq_models})')

if __name__ == "__main__":
    print("🚀 開始測試所有 API 模型...")
    
    anthropic_models = test_anthropic_models()
    gemini_models = test_gemini_models() 
    groq_models = test_groq_models()
    
    generate_updated_config(anthropic_models, gemini_models, groq_models)
    
    print("\n✅ 測試完成！請根據上面的結果更新你的模型選項。")