import os
import requests

CLAUDE_API_KEY = os.environ.get("CLAUDE_API_KEY")

def ask_claude(question, context):
    prompt = f"你是一个企业内部问答助手。基于以下内容回答用户问题：\n{{context}}\n\n问题：{{question}}\n\n回答："
    headers = {
        "x-api-key": CLAUDE_API_KEY,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }
    data = {
        "model": "claude-3-opus-20240229",
        "max_tokens": 1024,
        "messages": [
            {"role": "user", "content": prompt.format(context=context, question=question)}
        ]
    }
    res = requests.post("https://api.anthropic.com/v1/messages", headers=headers, json=data)
    return res.json().get("content", [{"text": "无回答"}])[0]["text"]