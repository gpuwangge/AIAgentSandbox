import json
import urllib.request

# 1. 配置你的本地 Ollama 接口与模型名称
OLLAMA_URL = "http://localhost:11434/v1/chat/completions"
MODEL_NAME = "hhao/qwen2.5-coder-tools:14b"

# 2. 构造请求 Payload
# "messages" 是聊天记录列表，用于把对话内容发给模型。
# 它必须是列表 []，因为一次请求可以携带多条消息，例如系统指令、用户问题、历史回答等。
# 这里只有一条消息。聊天补全接口会根据消息的 role 区分不同类型的对话内容。
# "role": "user" 表示这条消息来自用户，即用户给模型的提问或指令。
# "content" 保存这条消息的正文内容，也就是实际发送给模型的提示词。

# 除了 "user"，常见的角色还有：
# "system"：为模型设置整体行为、身份或规则，例如“始终用中文回答”。
# "assistant"：表示模型以前已经给出的回复，用于保留多轮聊天历史。
# 某些新版接口还支持 "developer"，用于应用开发者提供的高优先级指令。

# "temperature" 用于控制模型生成文字时的随机性或创造性。
# 0.2 是较低的值，通常使回答更稳定、更聚焦、相同输入下更接近固定答案。
# 一般来说，温度越高，回答越多样、随机或富有创意；温度越低，回答越保守、直接和一致。
# 常见取值范围是 0 到 2，但是否支持及可用范围仍要看你所调用的具体 API 和模型。官方文档说明，较低值如 0.2 会让输出更集中、更具确定性，而较高值如 0.8 会让输出更随机。

# "stream" 控制模型回复是否采用流式传输。
# False 表示不使用流式输出：程序会等待模型把完整回答生成完毕，然后一次性收到完整 JSON 响应。
# 如果改为 True，服务器会在模型逐步生成回复时，分多个小片段持续返回；程序可以边接收边打印文字，用户通常会更早看到开头内容。
# 流式返回与非流式返回的响应结构、读取方式通常不同；使用 False 时，代码往往可以直接从完整响应中提取最终文本。
payload = {
    "model": MODEL_NAME,
    "messages": [
        {"role": "user", "content": "Say ‘Hello World’ to me in one sentence, introduce yourself, and tell me your model name and version number."}
    ],
    "temperature": 0.2,
    "stream": False
}

# 通过 .encode("utf-8") 转换为 UTF-8 编码的字节数据
# headers: 给这次 HTTP 请求附加一个请求头，明确告诉 Ollama 服务端——“我发送过去的请求体是 JSON 格式。”
# Content-Type: application/json 告诉服务端：这些 UTF-8 字节需要按 JSON 规则解析。
# Ollama 接口需要读取并理解你的 payload。如果没有这行，服务端可能无法判断 data 是 JSON

# 其他常见header参数
# Authorization	携带身份验证信息，例如 Token	       示例："Bearer YOUR_TOKEN"
# User-Agent	标识发起请求的程序或客户端	           示例："my-python-app/1.0"
# Accept	    告诉服务器你希望接收什么格式的响应	    示例："application/json"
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

