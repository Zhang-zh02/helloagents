"""工具调用示例：给 SimpleAgent 注册计算器工具，观察 agent 何时调用工具。

运行（在仓库根目录执行）：
    E:\\Anaconda\\anaconda\\envs\\helloagents\\python.exe examples\\tools_demo.py
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from hello_agents import CalculatorTool, HelloAgentsLLM, SimpleAgent, ToolRegistry


def build_llm() -> "HelloAgentsLLM":
    missing = [k for k in ("LLM_MODEL_ID", "LLM_BASE_URL", "LLM_API_KEY") if not os.getenv(k)]
    if missing:
        sys.exit(f"缺少环境变量 {', '.join(missing)}；请把 .env.example 复制成 .env 并填好。")
    if "你的" in os.getenv("LLM_API_KEY", ""):
        sys.exit("请先把 .env 里的 LLM_API_KEY 换成真实的 API Key。")
    return HelloAgentsLLM()


def main() -> None:
    # 1) 准备工具注册表。SimpleAgent 只有在拿到 tool_registry 时才会开启工具调用
    registry = ToolRegistry()
    registry.register_tool(CalculatorTool())
    print(f"已注册工具：{registry.list_tools()}\n")

    # 2) 创建 agent，并明确告诉它工具的存在与使用边界
    agent = SimpleAgent(
        name="会算数的助手",
        llm=build_llm(),
        system_prompt=(
            "你是一个严谨的助手。涉及算术时必须调用 python_calculator 工具，"
            "不要自己心算；拿到工具结果后用自己的话给出结论。"
        ),
        tool_registry=registry,
        max_tool_iterations=3,
    )

    question = "帮我算一下 (12 * 34 + 56) 除以 8 是多少，保留两位小数。"
    print(f"用户：{question}\n")

    answer = agent.run(question)

    print(f"{agent.name}：{answer}\n")
    # last_run 里有本次运行的用量统计，便于理解一次工具调用消耗了什么
    if agent.last_run is not None:
        print(f"[统计] 模型调用次数：{agent.last_run.model_calls}")
        if getattr(agent.last_run, "usage", None):
            print(f"[统计] token 用量：{agent.last_run.usage}")


if __name__ == "__main__":
    main()
