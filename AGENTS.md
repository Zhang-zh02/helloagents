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

## 仓库

- 远端：https://github.com/Zhang-zh02/helloagents.git
- 主分支 `main`；fetch 走 HTTPS，push 走 SSH（`git@github.com:Zhang-zh02/helloagents.git`）。
- 本项目是纯 Python 包 `hello_agents`，目前没有 `pyproject.toml` / `requirements.txt`。
