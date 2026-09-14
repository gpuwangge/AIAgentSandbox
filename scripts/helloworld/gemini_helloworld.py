import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. 加载环境变量（自动读取 ../../.env）
load_dotenv("../../.env")
API_KEY = os.environ.get("GEMINI_API_KEY")

# 2. 初始化适配 Google OpenAI 兼容接口的客户端
client = OpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

try:
    response = client.chat.completions.create(
        model="gemini-3.6-flash",  # Gemini API 的标准 OpenAI 兼容模型标识
        messages=[
            {
                "role": "user",
                "content": "Say 'Hello World' to me in one sentence, introduce yourself, and tell me your model name and version number."
            }
        ]
    )

    content = response.choices[0].message.content
    print("Model Reply:")
    print(content)

except Exception as e:
    print(f"❌ Request failed: {e}")