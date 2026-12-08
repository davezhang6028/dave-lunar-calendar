#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""自动化校验 docs/*.ics 的 RFC 5545 合规性、脱敏与多成员多年度数据一致性。"""

import json
import re
import sys
from pathlib import Path

EXPECTED_2027_REMINDER_DATES = {
    1: "20270205",
    2: "20270307",
    3: "20270406",
    4: "20270505",
    5: "20270604",
    6: "20270703",
    7: "20270801",
    8: "20270831",
    9: "20270929",
    10: "20271028",
    11: "20271127",
    12: "20271227",
}


def unfold_ics(raw_text: str) -> list[str]:
    return raw_text.replace("\r\n ", "").replace("\r\n\t", "").split("\r\n")


def get_output_filename(member_id: str) -> str:
    return "lunar-fortune.ics" if member_id == "dave" else f"{member_id}-lunar-fortune.ics"


def validate_member(member_dir: Path, docs_dir: Path) -> list[str]:
    member_id = member_dir.name
    data_files = sorted(member_dir.glob("*.json"))
    ics_path = docs_dir / get_output_filename(member_id)
    errors: list[str] = []

    if not ics_path.exists():
        return [f"[{member_id}] 缺少生成的 .ics 文件: {ics_path}"]

    raw_text = ics_path.read_bytes().decode("utf-8")

    if "\n" in raw_text.replace("\r\n", ""):
        errors.append(f"[{member_id}] 发现非 CRLF (\\r\\n) 换行符")

    for idx, line in enumerate(raw_text.split("\r\n"), start=1):
        byte_len = len(line.encode("utf-8"))
        if byte_len > 75:
            errors.append(f"[{member_id}] 第 {idx} 行超出 75 字节限制 ({byte_len} bytes)")

    forbidden_names = ["\u5f20\u4f73\u70e8", "\u5f20\u76c8\u76c8", "\u76c8\u76c8"]
    for forbidden_name in forbidden_names:
        if forbidden_name in raw_text:
            errors.append(f"[{member_id}] 隐私检查失败：.ics 中包含未脱敏姓名")

    lines = unfold_ics(raw_text)
    if lines[0] != "BEGIN:VCALENDAR" or lines[-2] != "END:VCALENDAR":
        errors.append(f"[{member_id}] VCALENDAR 起止标记异常")

    events = []
    cur = None
    in_alarm = False
    for line in lines:
        if line == "BEGIN:VEVENT":
            cur = {"alarms": 0}
        elif line == "END:VEVENT" and cur is not None:
            events.append(cur)
            cur = None
        elif cur is not None:
            if line == "BEGIN:VALARM":
                in_alarm = True
                cur["alarms"] += 1
            elif line == "END:VALARM":
                in_alarm = False
            elif not in_alarm and ":" in line:
                k, v = line.split(":", 1)
                cur[k.split(";")[0]] = v

    expected_total = 0
    for df in data_files:
        yd = json.loads(df.read_text(encoding="utf-8"))
        expected_total += len(yd["months"]) + (1 if yd.get("overview_event") else 0)

    if len(events) != expected_total:
        errors.append(f"[{member_id}] 期望 {expected_total} 个 VEVENT，实际为 {len(events)}")

    seen_uids = set()
    seen_2027_months = {}
    for ev in events:
        uid = ev.get("UID", "")
        if uid in seen_uids:
            errors.append(f"[{member_id}] 发现重复 UID: {uid}")
        seen_uids.add(uid)
        if ev.get("alarms", 0) < 1:
            errors.append(f"[{member_id}] 事件缺少 VALARM: {uid}")

        if member_id in ("dave", "lisa"):
            m = re.search(r"-2027-m(\d{2})@", uid)
            if m:
                month_num = int(m.group(1))
                date_part = ev.get("DTSTART", "").split("T")[0]
                seen_2027_months[month_num] = (date_part, ev.get("SUMMARY", ""), ev.get("DESCRIPTION", ""))

    if member_id in ("dave", "lisa"):
        for m_num, expected_date in EXPECTED_2027_REMINDER_DATES.items():
            if m_num not in seen_2027_months:
                errors.append(f"[{member_id}] 缺少 2027 农历 {m_num} 月事件")
                continue
            actual_date, _, desc = seen_2027_months[m_num]
            if actual_date != expected_date:
                errors.append(f"[{member_id}] 2027 农历 {m_num} 月日期错误: 期望 {expected_date}, 实际 {actual_date}")
            if "宜" not in desc or "忌" not in desc:
                errors.append(f"[{member_id}] 2027 农历 {m_num} 月缺少宜/忌内容")

    if member_id == "dave":
        if "属龙" in seen_2027_months[2][2]:
            errors.append("[dave] 2027 二月误包含「属龙」")
        if "属龙" not in seen_2027_months[3][2]:
            errors.append("[dave] 2027 三月缺少「属龙」")
        if "事业内" not in seen_2027_months[12][2]:
            errors.append("[dave] 2027 十二月缺少「事业内」")

    if member_id == "lisa":
        overview_descs = [ev.get("DESCRIPTION", "") for ev in events if "-2027-overview@" in ev.get("UID", "")]
        if not overview_descs or "戊申日格" not in overview_descs[0]:
            errors.append("[lisa] 2027 总览缺少「戊申日格」")
        if overview_descs and "戊寅日格" in overview_descs[0]:
            errors.append("[lisa] 2027 总览误包含「戊寅日格」")
        if "出生地" in seen_2027_months[1][2]:
            errors.append("[lisa] 2027 正月误包含「出生地」")
        if "米色" not in seen_2027_months[8][2] or "咖啡色" not in seen_2027_months[8][2]:
            errors.append("[lisa] 2027 八月缺少旺运色「米色、咖啡色」")
        if "西面" not in seen_2027_months[11][2]:
            errors.append("[lisa] 2027 十一月缺少「西面」")

    if not errors:
        print(f"✅ [{member_id}] 校验通过 -> {ics_path.name} ({len(events)} 条日程, 年份 {[f.stem for f in data_files]})")
    return errors


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    data_dir = root / "data"
    docs_dir = root / "docs"

    all_errors: list[str] = []
    for member_dir in sorted(p for p in data_dir.iterdir() if p.is_dir()):
        all_errors.extend(validate_member(member_dir, docs_dir))

    if all_errors:
        print("❌ 校验失败：")
        for e in all_errors:
            print(f"  - {e}")
        sys.exit(1)

    print("✅ 全部成员日历校验通过！")


if __name__ == "__main__":
    main()
