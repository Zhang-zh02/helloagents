# 示例说明

这里的脚本按"从简单到复杂"排列，用来观察 HelloAgents 的四种 Agent 范式。

| 文件 | 范式 | 看点 |
|---|---|---|
| `quickstart.py` | SimpleAgent | 最小可运行：一次单轮问答，理解 `llm` + `system_prompt` |
| `tools_demo.py` | SimpleAgent + 工具 | `ToolRegistry` 注册 `CalculatorTool`，模型自己决定何时调用工具，`last_run` 里有调用次数与 token 用量 |
| `react_demo.py` | ReActAgent | 框架内置 `Thought` / `Finish` 工具，模型通过工具表达推理与收尾，`max_steps` 控制迭代上限 |
| `reflection_demo.py` | ReflectionAgent | 生成 → 自我评审 → 改进，`max_iterations` 控制打磨轮数 |
| `plan_solve_demo.py` | PlanSolveAgent | 规划器拆步骤（`generate_plan` 函数调用）→ 执行器逐步完成 → 汇总 |

## 准备

1. 复制配置模板并填入自己的 key：

   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```

   `DeepSeek` 的 key 在 https://platform.deepseek.com/api_keys 申请。`.env` 已被 `.gitignore` 忽略，不会提交。

2. 解释器固定用本项目的 conda 环境：

   ```
   E:\Anaconda\anaconda\envs\helloagents\python.exe
   ```

## 运行

**必须在仓库根目录执行**（脚本自身会把仓库根目录加进 `sys.path`，因为本项目还没 `pip install -e .`）：

```powershell
E:\Anaconda\anaconda\envs\helloagents\python.exe examples\quickstart.py
E:\Anaconda\anaconda\envs\helloagents\python.exe examples\tools_demo.py
E:\Anaconda\anaconda\envs\helloagents\python.exe examples\react_demo.py
E:\Anaconda\anaconda\envs\helloagents\python.exe examples\reflection_demo.py
E:\Anaconda\anaconda\envs\helloagents\python.exe examples\plan_solve_demo.py
```

## 常见问题

- **`ModuleNotFoundError: No module named 'hello_agents'`**：没有在仓库根目录运行，或用了别的 Python 解释器。
- **`必须提供API密钥（api_key参数或LLM_API_KEY环境变量）`**：`.env` 不存在或 `LLM_API_KEY` 是模板里的占位值。
- **`httpx.InvalidURL: Invalid port: ':1]'`**：`NO_PROXY` 里含有 `[::1]` 这种 httpx 解析不了的写法。把该变量改成 `localhost,127.0.0.1,::1`，或在使用代理的情况下让 `NO_PROXY` 只包含可解析的主机名。
- **`ConnectError` / 代理连接被拒绝**：`HTTP_PROXY` / `HTTPS_PROXY` 指向的本地代理没有运行；关掉这两个变量可直连 `api.deepseek.com`。
