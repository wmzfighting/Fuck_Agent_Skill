"""Count correction cues in one explicitly selected, local chat export."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

RULES = [
    ("擅自加戏", r"谁让你|只让你|别乱改|didn.t ask you to", "核对修改范围，保留用户原有改动。"),
    ("选择性失忆", r"又忘|说过了|早就[跟和]?你?说|already told you", "找出前文约束，交付前逐条复核。"),
    ("云验收", r"自己.{0,5}(?:点|看|试|跑)|测过吗|did you (?:even )?test", "实际操作原失败路径，注明未测部分。"),
    ("张口就来", r"数据呢|数据指标|瞎编|哪来的|made (?:that|this) up", "为关键数字核对来源、时间和分母。"),
    ("反复翻车", r"还是不行|又错了|怎么又|still (?:broken|fails|doesn.t work)", "复现原失败用例，换假设后重新验证。"),
]
SWEAR = re.compile(r"他妈的|卧槽|妈的|\bfuck(?:ing|ed)?\b", re.I)
DEMO = [
    "把保存改成下载，只改这两个字。",
    "谁让你把按钮颜色也改了？",
    "你他妈的自己点过吗？",
    "还是不行，你自己再点一下。",
    "这次对了。",
]


def messages(path):
    if not path.is_file():
        raise ValueError("请选择单个普通文件")
    with path.open(encoding="utf-8-sig") as stream:
        if path.suffix.lower() == ".jsonl":
            rows = (json.loads(line) for line in stream if line.strip())
        else:
            rows = json.load(stream)
            if isinstance(rows, dict):
                rows = rows.get("messages")
            if not isinstance(rows, list):
                raise ValueError("需要消息数组或 messages 数组")
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError("每条消息应为对象")
            if row.get("type") == "event_msg":  # avoid duplicate Codex events
                continue
            msg = row.get("message") or row.get("payload") or row
            if not isinstance(msg, dict) or msg.get("role") != "user":
                continue
            body = msg.get("content")
            if isinstance(body, str) and body.strip():
                yield body
            elif isinstance(body, list):
                parts = [p["text"] for p in body if isinstance(p, dict)
                         and p.get("type") in ("text", "input_text")
                         and isinstance(p.get("text"), str)]
                if any(part.strip() for part in parts):
                    yield "\n".join(parts)


def report(lines, checks=False):
    counts = Counter()
    total = matched = swears = 0
    first = None
    for total, line in enumerate(lines, 1):
        hits = [name for name, pattern, _ in RULES if re.search(pattern, line, re.I)]
        counts.update(hits)
        matched += bool(hits)
        swears += len(SWEAR.findall(line))
        if first is None and SWEAR.search(line):
            first = total
    if not total:
        raise ValueError("没有读到支持的 user 文本，请核对格式")
    if checks:
        return "\n".join("- " + check for name, _, check in RULES if counts[name]) or "暂无候选检查项"
    result = ["FUCK AGENT  /  红温小票", f"用户消息 {total} 条  ·  纠错线索 {matched} 条",
              f"粗口词命中 {swears} 次  ·  首次命中 " + (f"第 {first} 条" if first else "无")]
    for name, n in counts.most_common():
        result.append(f"{name}  {'█' * min(n, 16)} {n}")
    result.append("仅按关键词统计，同一条可命中多类。")
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("file", type=Path, nargs="?")
    source.add_argument("--demo", action="store_true")
    parser.add_argument("--checks", action="store_true", help="Print suggested checks only")
    args = parser.parse_args()
    try:
        print(report(DEMO if args.demo else messages(args.file), args.checks))
    except (OSError, ValueError) as exc:
        if isinstance(exc, (OSError, UnicodeError, json.JSONDecodeError)):
            parser.error("文件无法读取或 JSON 格式错误，请检查 UTF-8 编码和扩展名")
        parser.error(str(exc))


if __name__ == "__main__":
    main()
