from dotenv import load_dotenv

import requests
import os

load_dotenv()
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")  # 强烈建议用环境变量
DEEPSEEK_MODEL = "deepseek-chat"


class DeepSeekClient:
    def __init__(self):
        if not DEEPSEEK_API_KEY:
            raise RuntimeError("请先设置环境变量 DEEPSEEK_API_KEY")

        self.api_url = DEEPSEEK_API_URL
        self.api_key = DEEPSEEK_API_KEY
        self.model = DEEPSEEK_MODEL

    def chat(self, user_text: str, system_prompt: str | None = None) -> str:
        """
        调用 DeepSeek 聊天接口，返回模型回复文本
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        messages = []
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })

        messages.append({
            "role": "user",
            "content": user_text
        })

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7
        }

        resp = requests.post(
            self.api_url,
            headers=headers,
            json=payload,
            timeout=30
        )

        resp.raise_for_status()

        data = resp.json()
        return data["choices"][0]["message"]["content"]
