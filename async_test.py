import asyncio
from contextlib import aclosing


# ─────────────────────────────────────────────
# 第 0 层：最底层数据源 —— 模拟异步 IO 读文件
# ─────────────────────────────────────────────
async def read_lines(path: str):
    """逐个异步地产出原始行（模拟网络/文件 IO）"""
    # 假装这是个文件，实际用 asyncio.sleep 模拟 IO 延迟
    fake_file = ["INFO hello", "DEBUG x=1", "ERROR boom", "INFO done"]
    try:
        for line in fake_file:
            await asyncio.sleep(0.01)   # 模拟 IO 等待
            yield line
    finally:
        print("[read_lines] 清理：关闭文件句柄")


# ─────────────────────────────────────────────
# 第 1 层：解析 —— 把原始行变成结构化记录
# ─────────────────────────────────────────────
async def parse_records(path: str):
    """消费上游行，产出 (level, message) 元组"""
    async with aclosing(read_lines(path)) as src:   # ← 保证底层被关
        async for line in src:
            level, _, msg = line.partition(" ")
            yield {"level": level, "msg": msg}


# ─────────────────────────────────────────────
# 第 2 层：过滤 —— 只要 ERROR
# ─────────────────────────────────────────────
async def filter_errors(path: str):
    async with aclosing(parse_records(path)) as src:
        async for rec in src:
            if rec["level"] == "ERROR":
                yield rec


# ─────────────────────────────────────────────
# 第 3 层：格式化 —— 转成字符串（对应你的 _run_loop）
# ─────────────────────────────────────────────
async def format_errors(path: str):
    async with aclosing(filter_errors(path)) as src:
        async for rec in src:
            yield f"!!! {rec['msg']}"


# ─────────────────────────────────────────────
# 最外层消费者
# ─────────────────────────────────────────────
async def main():
    async with aclosing(format_errors("app.log")) as stream:
        async for line in stream:
            print("收到:", line)


asyncio.run(main())