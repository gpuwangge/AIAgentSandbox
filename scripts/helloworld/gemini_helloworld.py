import os
import json
import urllib.request

# 1. 尝试从本地 .env 文件读取 API Key
if os.path.exists("../../.env"):
    with open("../../.env", "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                os.environ["GEMINI_API_KEY"] = line.strip().split("=", 1)[1].strip('"\'')

# 2. 填入你的 Gemini API Key
API_KEY = os.environ.get("GEMINI_API_KEY")
#print(API_KEY)
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent?key={API_KEY}"

# 3. 构造请求数据
payload = {
    "contents": [{"parts": [{"text": "Say ‘Hello World’ to me in one sentence, introduce yourself, and tell me your model name and version number."}]}]
}
data = json.dumps(payload).encode("utf-8")

# 4. 使用 Python 自带的 urllib 发送请求
req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

# with urllib.request.urlopen(req) as response:
#     result = json.loads(response.read().decode("utf-8"))
#     print(result["candidates"][0]["content"]["parts"][0]["text"])

#带错误捕获的发送逻辑
try:
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode("utf-8"))
        content = result["candidates"][0]["content"]["parts"][0]["text"]
        print("Model Reply:")
        print(content)

except urllib.error.HTTPError as e:
    # Wrong API key, model name, or other issues
    error_body = e.read().decode("utf-8")
    print(f"\n❌ HTTP Error Code: {e.code}")
    print(f"Error Details: {error_body}")

except urllib.error.URLError as e:
    print(f"\n❌ Can not connect to Google nodes: {e.reason}")



