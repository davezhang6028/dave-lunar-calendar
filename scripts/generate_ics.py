#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成跨年度长期订阅的 Dave 农历运势日历（RFC 5545 标准 .ics 文件）。
自动扫描 data/*.json（按年份排序，如 2027.json、2028.json...），合并输出至永久固定路径：
  docs/lunar-fortune.ics

方案 A：每个月度事件安排在「农历初一的前一天」09:00-09:30（Asia/Shanghai），
并内嵌 VALARM（准点提醒），同时兼容 Apple 日历与 Google 日历默认通知机制。
后续新增年份数据时，手机端无需重新订阅，会自动拉取新年度日程。
"""

import json
from datetime import datetime, timezone
from pathlib import Path

CALENDAR_NAME = "Dave农历运势日历"
CALENDAR_DESC = (
    "Dave个人跨年度农历月度运势与宜忌提醒订阅日历。"
    "每月农历初一前一天触发提醒，涵盖当月属性、运势概况、建议活动/佩戴及规避事项。"
)
PRODID = "-//Dave Personal Calendar//Lunar Fortune//ZH"
TZID = "Asia/Shanghai"


def escape_ics_text(text: str) -> str:
    """RFC 5545 Section 3.3.11 TEXT escaping."""
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\n")
        .replace("\n", "\\n")
    )


def fold_line(line: str, limit: int = 75) -> str:
    """RFC 5545 Section 3.1 line folding at <= 75 UTF-8 octets."""
    encoded = line.encode("utf-8")
    if len(encoded) <= limit:
        return line

    chunks = []
    current = ""
    current_bytes = 0

    for ch in line:
        ch_bytes = len(ch.encode("utf-8"))
        if current_bytes + ch_bytes > limit:
            chunks.append(current)
            current = " " + ch
            current_bytes = 1 + ch_bytes
        else:
            current += ch
            current_bytes += ch_bytes

    if current:
        chunks.append(current)
    return "\r\n".join(chunks)


def build_monthly_description(year_data: dict, m: dict) -> str:
    yi_lines = "\n".join(f"• {item}" for item in m["yi"])
    ji_lines = "\n".join(f"• {item}" for item in m["ji"])
    return (
        f"📅 明日为 {year_data['year']} {year_data['ganzhi']}农历{m['lunar_label']}初一（公历 {m['lunar_first_day']}）\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"【当月属性】{m['attribute']}\n"
        f"【运势概况】{m['fortune']}\n\n"
        f"✅ 宜 / 建议活动与佩戴：\n{yi_lines}\n\n"
        f"⚠️ 忌 / 规避事项、方位与生肖：\n{ji_lines}\n\n"
        f"💡 全年常驻提醒：{year_data['annual_note']}"
    )


def build_vevent(
    uid: str,
    dtstamp: str,
    date_str: str,
    start_time: str,
    end_time: str,
    summary: str,
    description: str,
) -> list[str]:
    return [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{dtstamp}",
        f"DTSTART;TZID={TZID}:{date_str}T{start_time}",
        f"DTEND;TZID={TZID}:{date_str}T{end_time}",
        f"SUMMARY:{escape_ics_text(summary)}",
        f"DESCRIPTION:{escape_ics_text(description)}",
        "STATUS:CONFIRMED",
        "TRANSP:TRANSPARENT",
        "BEGIN:VALARM",
        "ACTION:DISPLAY",
        "TRIGGER:PT0M",
        f"DESCRIPTION:{escape_ics_text(summary)}",
        "END:VALARM",
        "END:VEVENT",
    ]


def load_all_years(data_dir: Path) -> list[dict]:
    files = sorted(data_dir.glob("*.json"))
    if not files:
        raise FileNotFoundError(f"未在 {data_dir} 下找到任何年度 JSON 数据文件")
    return [json.loads(f.read_text(encoding="utf-8")) for f in files]


def generate_ics(years_data: list[dict]) -> str:
    dtstamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{escape_ics_text(CALENDAR_NAME)}",
        f"X-WR-CALDESC:{escape_ics_text(CALENDAR_DESC)}",
        f"X-WR-TIMEZONE:{TZID}",
        "REFRESH-INTERVAL;VALUE=DURATION:P1D",
        "X-PUBLISHED-TTL:P1D",
        "BEGIN:VTIMEZONE",
        f"TZID:{TZID}",
        "BEGIN:STANDARD",
        "DTSTART:19700101T000000",
        "TZOFFSETFROM:+0800",
        "TZOFFSETTO:+0800",
        "TZNAME:CST",
        "END:STANDARD",
        "END:VTIMEZONE",
    ]

    for yd in years_data:
        year = yd["year"]
        owner = yd.get("owner_alias", "Dave")

        # 1. 年度总览事件（可选）
        ov = yd.get("overview_event")
        if ov:
            lines.extend(
                build_vevent(
                    uid=ov["uid"],
                    dtstamp=dtstamp,
                    date_str=ov["date"],
                    start_time=ov["start_time"],
                    end_time=ov["end_time"],
                    summary=ov["summary"],
                    description=ov["description"],
                )
            )

        # 2. 各农历月度提醒事件（农历初一前一天 09:00-09:30）
        for m in yd["months"]:
            is_leap = m.get("is_leap", False)
            leap_tag = "leap-" if is_leap else ""
            uid = f"dave-lunar-fortune-{year}-{leap_tag}m{m['month_num']:02d}@personal-calendar"
            summary = f"【明日农历{m['lunar_label']}初一·{m['attribute']}】{owner}当月运势与宜忌提醒"
            description = build_monthly_description(yd, m)
            lines.extend(
                build_vevent(
                    uid=uid,
                    dtstamp=dtstamp,
                    date_str=m["reminder_date"],
                    start_time=m.get("start_time", "090000"),
                    end_time=m.get("end_time", "093000"),
                    summary=summary,
                    description=description,
                )
            )

    lines.append("END:VCALENDAR")
    folded = [fold_line(line) for line in lines]
    return "\r\n".join(folded) + "\r\n"


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    data_dir = root / "data"
    out_path = root / "docs" / "lunar-fortune.ics"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    years_data = load_all_years(data_dir)
    ics_content = generate_ics(years_data)
    out_path.write_bytes(ics_content.encode("utf-8"))

    year_list = ", ".join(str(y["year"]) for y in years_data)
    print(f"Generated {out_path} for years [{year_list}] ({len(ics_content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
