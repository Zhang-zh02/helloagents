"""计划-执行（Plan & Solve）示例：先由规划器拆步骤，再逐步执行并汇总。

运行（在仓库根目录执行）：
    E:\\Anaconda\\anaconda\\envs\\helloagents\\python.exe examples\\plan_solve_demo.py
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from hello_agents import HelloAgentsLLM, PlanSolveAgent


def build_llm() -> "HelloAgentsLLM":
    missing = [k for k in ("LLM_MODEL_ID", "LLM_BASE_URL", "LLM_API_KEY") if not os.getenv(k)]
    if missing:
        sys.exit(f"缺少环境变量 {', '.join(missing)}；请把 .env.example 复制成 .env 并填好。")
    if "你的" in os.getenv("LLM_API_KEY", ""):
        sys.exit("请先把 .env 里的 LLM_API_KEY 换成真实的 API Key。")
    return HelloAgentsLLM()


def main() -> None:
    agent = PlanSolveAgent(
        name="规划助手",
        llm=build_llm(),
        planner_prompt="你是规划专家，把问题拆成 3 到 5 个有序、可独立执行的步骤。",
    )

    question = "我零基础想用两周入门 Python 数据分析，请给出可执行的步骤安排，并说明每步的目标。"
    print(f"用户：{question}\n")

    answer = agent.run(question)
    print(f"{agent.name}：\n{answer}")


if __name__ == "__main__":
    main()
