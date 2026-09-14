from openai import OpenAI

# 初始化客户端，配置本地 Ollama 服务地址
# 注意：v1 路径会被 SDK 自动追加，base_url 写到 http://localhost:11434/v1 即可
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # Ollama 不需要真实的 API Key，但 SDK 必填，填任意字符串即可
)

MODEL_NAME = "hhao/qwen2.5-coder-tools:14b"

try:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": "Say 'Hello World' to me in one sentence, introduce yourself, and tell me your model name and version number."
            }
        ],
        temperature=0.2,
        stream=False
    )

    content = response.choices[0].message.content
    print("Model Reply:")
    print(content)

except Exception as e:
    print(f"❌ Request failed. Please ensure Ollama service is running. Error: {e}")