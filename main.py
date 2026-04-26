import json
import sys
from pathlib import Path

# ===================== 基本配置 =====================

# 作者列表文件（每行一个作者）
authors_file = Path("authors.txt")

# 模板 JSON 文件列表
templates = ["base_usual.json"]

# ===================== 读取作者 =====================

# 读取 authors.txt，并：
# - 去掉换行符
# - 过滤空行
authors = [
    line.strip()
    for line in authors_file.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

# 总任务数 = 作者数 × 模板数
total = len(authors) * len(templates)
count = 0  # 当前进度

# ===================== UI：隐藏光标 =====================

# \033[?25l → 隐藏光标（让进度显示更干净）
sys.stdout.write("\033[?25l")
sys.stdout.flush()

# ===================== 核心函数 =====================

def replace_placeholder(obj, author):
    """
    递归替换 JSON 中的 "AUTHOR_PLACEHOLDER"

    支持：
    - dict（字典）
    - list（列表）
    - str（字符串）

    思路：
    JSON 本质是嵌套结构 → 递归遍历 → 遇到字符串就替换
    """

    # 如果是字典 → 遍历每个 key/value
    if isinstance(obj, dict):
        return {
            k: replace_placeholder(v, author)
            for k, v in obj.items()
        }

    # 如果是列表 → 遍历每个元素
    elif isinstance(obj, list):
        return [
            replace_placeholder(item, author)
            for item in obj
        ]

    # 如果是字符串 → 执行替换
    elif isinstance(obj, str):
        return obj.replace("AUTHOR_PLACEHOLDER", author)

    # 其他类型（数字、布尔、None）→ 原样返回
    else:
        return obj

# ===================== 主逻辑 =====================

try:
    # 遍历每个作者
    for author in authors:

        # 遍历每个模板
        for template in templates:
            template_path = Path(template)

            # ---------- 提取 tag ----------
            # 例如：base_usual.json → usual
            tag = template_path.stem.split("_")[-1]

            # ---------- 读取 JSON ----------
            data = json.loads(
                template_path.read_text(encoding="utf-8")
            )

            # ---------- 替换占位符 ----------
            data = replace_placeholder(data, author)

            # ---------- 输出文件 ----------
            # 例如：runtime_作者名_usual.json
            output_file = Path(f"runtime_{author}_{tag}.json")

            output_file.write_text(
                json.dumps(
                    data,
                    ensure_ascii=False,  # 保留中文
                    indent=2             # 美化缩进
                ),
                encoding="utf-8"
            )

            # ---------- 更新进度 ----------
            count += 1
            sys.stdout.write(
                f"\r\033[2K[{count}/{total}] Generated {output_file.name}"
            )
            sys.stdout.flush()

# ===================== 收尾 =====================

finally:
    # \033[?25h → 恢复光标显示
    sys.stdout.write("\n\033[?25h")
    sys.stdout.flush()
