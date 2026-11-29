"""反思（Reflection）示例：生成 → 自我评审 → 改进，最多 max_iterations 轮。

运行（在仓库根目录执行）：
    E:\\Anaconda\\anaconda\\envs\\helloagents\\python.exe examples\\reflection_demo.py
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from hello_agents import HelloAgentsLLM, ReflectionAgent


def build_llm() -> "HelloAgentsLLM":
    missing = [k for k in ("LLM_MODEL_ID", "LLM_BASE_URL", "LLM_API_KEY") if not os.getenv(k)]
    if missing:
        sys.exit(f"缺少环境变量 {', '.join(missing)}；请把 .env.example 复制成 .env 并填好。")
    if "你的" in os.getenv("LLM_API_KEY", ""):
        sys.exit("请先把 .env 里的 LLM_API_KEY 换成真实的 API Key。")
    return HelloAgentsLLM(temperature=0.3)


def main() -> None:
    # max_iterations 越大，模型自我打磨的轮数越多，token 消耗也越高
    agent = ReflectionAgent(
        name="反思助手",
        llm=build_llm(),
        max_iterations=2,
    )

    question = "用 Python 写一个判断整数是否为素数的函数，要求处理 0、1 和负数，并给出三个测试用例。"
    print(f"用户：{question}\n")

    answer = agent.run(question)
    print(f"{agent.name}：\n{answer}")


if __name__ == "__main__":
    main()
