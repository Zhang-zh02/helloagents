"""ReAct 示例：Thought / 工具调用 / Finish 的循环。

运行（在仓库根目录执行）：
    E:\\Anaconda\\anaconda\\envs\\helloagents\\python.exe examples\\react_demo.py
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from hello_agents import CalculatorTool, HelloAgentsLLM, ReActAgent, ToolRegistry


def build_llm() -> "HelloAgentsLLM":
    missing = [k for k in ("LLM_MODEL_ID", "LLM_BASE_URL", "LLM_API_KEY") if not os.getenv(k)]
    if missing:
        sys.exit(f"缺少环境变量 {', '.join(missing)}；请把 .env.example 复制成 .env 并填好。")
    if "你的" in os.getenv("LLM_API_KEY", ""):
        sys.exit("请先把 .env 里的 LLM_API_KEY 换成真实的 API Key。")
    return HelloAgentsLLM()


def main() -> None:
    registry = ToolRegistry()
    registry.register_tool(CalculatorTool())

    # ReAct 不需要手写提示词：框架内置 Thought 与 Finish 两个工具，
    # 模型通过它们表达推理过程与最终答案；max_steps 限制最多迭代几轮
    agent = ReActAgent(
        name="ReAct 助手",
        llm=build_llm(),
        tool_registry=registry,
        max_steps=5,
    )

    question = "小明买 3 本书每本 45 元，又买 2 支笔每支 6 元，总共花了多少钱？"
    print(f"用户：{question}\n")

    answer = agent.run(question)
    print(f"{agent.name}：{answer}")


if __name__ == "__main__":
    main()
