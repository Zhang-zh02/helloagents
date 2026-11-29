# 项目约定

## Python 解释器（强制）

本项目所有 Python 相关操作，统一使用 conda 环境 `helloagents`：

```
E:\Anaconda\anaconda\envs\helloagents\python.exe
```

- Python 版本 3.13.18（64 位）
- **运行代码**：`& "E:\Anaconda\anaconda\envs\helloagents\python.exe" <脚本或 -m 模块>`
- **安装依赖**：`& "E:\Anaconda\anaconda\envs\helloagents\python.exe" -m pip install <包名>`
- 不要使用 `base`、`llm`、`agent`、`my_env`、`py312` 等其它 conda 环境，也不要用系统 Python（如 `D:\python2_programs\python\python3.9`）。
- 不要为这个项目另建 `venv` / `.venv`，除非用户明确要求。
- 调用 `git`、`pip` 等命令时不要依赖 PATH 里默认的 python；一律写全绝对路径，避免命错环境。

## 运行方式

- 依赖已按 `requirements.txt` 装进 `helloagents` 环境（`-e .` 未执行：仓库缺 `pyproject.toml`，所以包只能在仓库根目录下 import）。
- 示例脚本：`examples/` 下 5 个（quickstart / tools_demo / react_demo / reflection_demo / plan_solve_demo），**必须在仓库根目录运行**：
  `& "E:\Anaconda\anaconda\envs\helloagents\python.exe" examples\quickstart.py`
- LLM 配置读 `.env`（`LLM_MODEL_ID` / `LLM_BASE_URL` / `LLM_API_KEY` / `LLM_TIMEOUT`），模板见 `.env.example`，当前选型为 DeepSeek（`https://api.deepseek.com/v1`，`deepseek-chat`）。
- 在本会话（DSH）里跑任何 HTTP 调用前，若报 `httpx.InvalidURL: Invalid port: ':1]'`，是 DSH 注入的 `NO_PROXY` 含 `[::1]` 所致，需在进程内把它改成 `localhost,127.0.0.1,::1`。

## 仓库

- 远端：https://github.com/Zhang-zh02/helloagents.git
- 主分支 `main`；fetch 走 HTTPS，push 走 SSH（`git@github.com:Zhang-zh02/helloagents.git`）。
- 本项目是纯 Python 包 `hello_agents`，依赖清单在 `requirements.txt`，但缺少 `pyproject.toml`（因此暂不支持 `pip install -e .`）。
