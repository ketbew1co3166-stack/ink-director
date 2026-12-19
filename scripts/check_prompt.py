"""Read one UTF-8 prompt per file. Count characters and optionally check a timeline."""
import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import sys

SPAN = re.compile(
    r"^[^\S\n]*(?:[-*]\s+)?(?:【|\[)?\s*(\d+(?:\.\d+)?)\s*秒?"
    r"\s*(?:–|—|-|~|～|至|到)\s*(\d+(?:\.\d+)?)\s*秒"
)


def positive(raw):
    try:
        value = Decimal(raw)
    except InvalidOperation:
        value = Decimal(0)
    if not value.is_finite() or value <= 0:
        raise argparse.ArgumentTypeError("秒数须大于零")
    return value


def inspect_prompt(body, seconds=None, limit=None):
    body = body.replace("\r\n", "\n").replace("\r", "\n").strip()
    chars = len(body)
    solid = len(re.sub(r"\s+", "", body))
    summary = [f"正文 {chars} 字符", f"去空白 {solid} 字符"]
    problems = []
    if not body:
        problems.append("正文为空")
    if limit is not None and chars > limit:
        problems.append(f"含空白超出 {chars - limit} 字符")
    if seconds is None:
        return summary, problems
    end = Decimal(0)
    count = 0
    for line, text in enumerate(body.splitlines(), 1):
        match = SPAN.match(text)
        if not match:
            continue
        count += 1
        start, stop = map(Decimal, match.groups())
        if stop <= start:
            problems.append(f"第 {line} 行起止顺序有误 {start}–{stop} 秒")
            continue
        if start > end:
            problems.append(f"第 {line} 行前缺少 {end}–{start} 秒")
        elif start < end:
            problems.append(f"第 {line} 行重叠或倒序，起点 {start} 秒，前段到 {end} 秒")
        end = max(end, stop)
    if count == 0:
        problems.append("未找到行首的秒段，无法核对时间轴")
    else:
        summary.append(f"{count} 段，止于 {end} 秒")
        if end != seconds:
            problems.append(f"终点应为 {seconds} 秒，当前 {end} 秒")
    return summary, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="UTF-8 文件，每集一个。- 表示标准输入")
    parser.add_argument("--seconds", type=positive, help="期望的单集秒数。省略时只查字数")
    parser.add_argument("--limit", type=int, help="正文字符上限，含内部空白，换行按一个字符计")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("字数上限须为正整数")
    failed = False
    for filename in args.files:
        try:
            data = sys.stdin.buffer.read() if filename == "-" else Path(filename).read_bytes()
            summary, issues = inspect_prompt(data.decode("utf-8-sig"), args.seconds, args.limit)
        except (OSError, UnicodeError) as exc:
            print(f"{filename}  无法读取  {exc}", file=sys.stderr)
            failed = True
            continue
        label = "待核对" if issues else "通过"
        print(f"{filename}  {label}  " + "，".join(summary))
        for issue in issues:
            print(f"  - {issue}")
        failed = failed or bool(issues)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
