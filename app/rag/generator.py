from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()


class LLMGenerator:
    def __init__(self):
        api_key = os.getenv("DEEPSEEK_API_KEY")
        base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")

        if not api_key:
            raise ValueError("DEEPSEEK_API_KEY is not set in .env")

        self.client = OpenAI(api_key=api_key, base_url=base_url)

    def generate_answer(self, question: str, context_chunks: list[dict]) -> str:
        context = "\n\n".join(
    
    [
        f"来源文件: {chunk['source']} | 片段ID: {chunk['chunk_id']}\n内容: {chunk['text']}"
        for chunk in context_chunks
    ]
        )

        prompt = f"""
你是一个企业知识助手。
请严格根据提供的资料回答用户的问题。
如果资料中没有答案，请回答：我在资料中没有找到相关信息。

资料：
{context}

问题：
{question}

请用简洁、专业的中文回答。
最后附上：
参考来源：xxx
"""

        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个企业知识助手。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )

        return response.choices[0].message.content.strip()