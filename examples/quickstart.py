"""最小示例：用 SimpleAgent 跑一次单轮问答。

运行（在仓库根目录执行）：
    E:\\Anaconda\\anaconda\\envs\\helloagents\\python.exe examples\\quickstart.py
"""

import os
import sys
from pathlib import Path

# 本项目还没 pip install -e .，所以把仓库根目录放进 sys.path，才能 import hello_agents
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

# 读取仓库根目录下的 .env（LLM_MODEL_ID / LLM_API_KEY / LLM_BASE_URL）
load_dotenv(ROOT / ".env")

from hello_agents import HelloAgentsLLM, SimpleAgent


def build_llm(temperature: float = 0.7) -> "HelloAgentsLLM":
    """按 .env 里的配置创建 LLM，缺少配置时给出明确提示。"""
    missing = [k for k in ("LLM_MODEL_ID", "LLM_BASE_URL", "LLM_API_KEY") if not os.getenv(k)]
    if missing:
        sys.exit(f"缺少环境变量 {', '.join(missing)}；请把 .env.example 复制成 .env 并填好。")
    if "你的" in os.getenv("LLM_API_KEY", ""):
        sys.exit("请先把 .env 里的 LLM_API_KEY 换成真实的 API Key。")
    return HelloAgentsLLM(temperature=temperature)


def main() -> None:
    llm = build_llm()

    agent = SimpleAgent(
        name="小助",
        llm=llm,
        system_prompt="你是一名耐心的 Python 老师，回答简洁，必要时给出一行示例代码。",
    )

    question = "用一句话解释什么是 AI Agent。"
    print(f"用户：{question}\n")

    answer = agent.run(question)
    print(f"{agent.name}：{answer}")


if __name__ == "__main__":
    main()
