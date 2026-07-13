from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0,
#     api_key=os.getenv("OPENAI_API_KEY")
# )

llm = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY"),
    model="meta-llama/llama-3-8b-instruct"
)


# async def call_llm(prompt: str):
#     return await llm.apredict(prompt)

async def call_llm(prompt: str):
    response = await llm.ainvoke(prompt)
    return response.content
