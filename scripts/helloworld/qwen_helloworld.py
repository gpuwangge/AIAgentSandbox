import json
import urllib.request

# 1. 配置你的本地 Ollama 接口与模型名称
OLLAMA_URL = "http://localhost:11434/v1/chat/completions"
MODEL_NAME = "hhao/qwen2.5-coder-tools:14b"

# 2. 构造请求 Payload
payload = {
    "model": MODEL_NAME,
    "messages": [
        {"role": "user", "content": "Say ‘Hello World’ to me in one sentence, introduce yourself, and tell me your model name and version number."}
    ],
    "temperature": 0.2,
    "stream": False
}

req = urllib.request.Request(
    OLLAMA_URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

# 3. 发送请求并打印回复
try:
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode("utf-8"))
        content = result["choices"][0]["message"]["content"]
        print("Model Reply:")
        print(content)
except Exception as e:
    print(f"❌ Request failed. Please ensure Ollama service is running. Error: {e}")

