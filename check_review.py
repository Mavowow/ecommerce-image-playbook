"""Check a local review sheet and output files offline. 离线核对审图表与文件。"""

import argparse
import csv
import sys
from pathlib import Path

COLUMNS = ["编号", "商品与款式", "用途", "通过条件", "依据", "结果文件", "状态", "备注"]
EN_COLUMNS = [
    "ID", "Product and variant", "Use", "Acceptance criteria",
    "Reference", "Output file", "Status", "Notes",
]


def check(ledger, output):
    if not output.is_dir():
        raise ValueError(f"Output directory not found / 找不到交付目录 {output}")

    errors = []
    identifiers = set()
    filenames = set()
    count = 0
    with ledger.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        header = next(rows, [])
        if header not in (COLUMNS, EN_COLUMNS):
            raise ValueError("Keep the original column headers and order / 请保留模板表头和列顺序")
        en = header == EN_COLUMNS
        approved = "Approved" if en else "通过"
        for cells in rows:
            if not any(cell.strip() for cell in cells):
                continue
            count += 1
            line = f"Row {rows.line_num}" if en else f"第 {rows.line_num} 行"
            if len(cells) != len(header):
                errors.append(f"{line} " + ("Wrong column count" if en else "列数不符"))
                continue
            values = [s.strip() for s in cells]
            code, _, _, _, _, name, status, _ = values
            label = f"{line} {code}".strip()
            missing = [key for key, value in zip(header[:-1], values) if not value]
            if missing:
                message = "Missing " + ", ".join(missing) if en else "缺少" + "、".join(missing)
                errors.append(f"{label} {message}")
            if code and code.casefold() in identifiers:
                errors.append(f"{label} " + ("Duplicate ID" if en else "编号重复"))
            identifiers.add(code.casefold())
            if status and status != approved:
                message = f"Not approved ({status})" if en else f"尚未通过审图（{status}）"
                errors.append(f"{label} {message}")

            if not name:
                continue
            if name.casefold() in filenames:
                message = "Duplicate filename" if en else "重复使用文件"
                errors.append(f"{label} {message} {name}")
            filenames.add(name.casefold())
            if Path(name).name != name or "/" in name or "\\" in name or name == "..":
                message = "Enter only the filename" if en else "只填文件名，去掉路径"
                errors.append(f"{label} {message}")
                continue
            path = output / name
            if path.is_symlink() or not path.is_file() or path.stat().st_size == 0:
                message = "Missing, empty or linked file" if en else "文件缺失、为空或是符号链接"
                errors.append(f"{label} {message} {name}")
    if not count:
        raise ValueError("No images listed / 审图表中没有交付项目")
    return count, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path, help="UTF-8 review CSV / 审图表")
    parser.add_argument("output", type=Path, help="Output directory / 交付目录")
    args = parser.parse_args()
    try:
        count, errors = check(args.ledger, args.output)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print(f"{count} rows marked approved. Files present. Human review is still required.")
    print(f"表内 {count} 项已标为通过，文件齐全。图片内容仍须人工核对。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
