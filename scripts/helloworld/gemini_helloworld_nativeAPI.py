import os
import json
import urllib.request

# 1. 尝试从本地 .env 文件读取 API Key
if os.path.exists("../../.env"):
    with open("../../.env", "r", encoding="utf-8") as f:
        for line in f: # 逐行读取 .env 文件中的内容
            if line.startswith("GEMINI_API_KEY="):
                os.environ["GEMINI_API_KEY"] = line.strip().split("=", 1)[1].strip('"\'')

# 2. 填入你的 Gemini API Key
API_KEY = os.environ.get("GEMINI_API_KEY")
#print(API_KEY)
# url：请求要发送到的 Gemini API 地址
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent?key={API_KEY}"

# 3. 构造请求数据
# contents：请求中的对话内容列表；当前只有一条用户内容
# parts：该内容的组成部分列表
# text：实际发送给 Gemini 模型的提示词内容
# 将 payload 字典转换为 JSON 格式的字符串
payload = {
    "contents": [{"parts": [{"text": "Say ‘Hello World’ to me in one sentence, introduce yourself, and tell me your model name and version number."}]}]
}
# 通过 .encode("utf-8") 转换为 UTF-8 编码的字节数据
data = json.dumps(payload).encode("utf-8")

# 4. 使用 Python 自带的 urllib 发送请求
# urllib 发送 POST 请求时，data 通常需要是 bytes 类型
# data=data：附带请求体数据；因为传入了 data，urllib 通常会以 POST 方式发送请求
# Content-Type: application/json：告诉服务器，请求体 data 的格式是 JSON
req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

# with urllib.request.urlopen(req) as response:
#     result = json.loads(response.read().decode("utf-8"))
#     print(result["candidates"][0]["content"]["parts"][0]["text"])

#带错误捕获的发送逻辑
try:
    # 使用 urlopen() 发送 req 请求，并把服务器响应保存到 response 变量中
    # 如果请求成功，response 中会包含 HTTP 响应数据
    with urllib.request.urlopen(req) as response:
        # .decode("utf-8")：将二进制响应转换为 UTF-8 文本
        # json.loads()：将 JSON 格式文本转换为 Python 字典，并保存到 result 变量中
        # 按 Gemini API 的响应结构逐层获取模型生成的文本并打印
        # candidates[0]：取第一个候选回答
        # content：候选回答的内容
        # parts[0]：取内容中的第一个文本部分
        # text：最终的模型回复文字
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



