#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成 2027 丁未年 Dave 农历运势订阅日历（RFC 5545 标准 .ics 文件）。
方案 A：每个月度事件安排在「农历初一的前一天」09:00-09:30（Asia/Shanghai），
并内嵌 VALARM（准点提醒），同时兼容 Apple 日历与 Google 日历默认通知机制。
"""

from datetime import datetime, timezone
from pathlib import Path

CALENDAR_NAME = "2027丁未年·Dave农历运势日历"
CALENDAR_DESC = (
    "2027丁未年（属羊）Dave个人农历月度运势与宜忌提醒日历。"
    "每月农历初一前一天触发提醒，涵盖当月属性、运势概况、建议活动/佩戴及规避事项。"
)
PRODID = "-//Dave Personal Calendar//Lunar Fortune 2027//ZH"
TZID = "Asia/Shanghai"

# 2027 丁未年（无闰月）全年总览 + 12 个农历月精确数据（经 NSCalendarIdentifierChinese 东八区核验）
ANNUAL_EVENT = {
    "uid": "dave-lunar-fortune-2027-overview@personal-calendar",
    "date": "20270205",
    "start_time": "083000",
    "end_time": "090000",
    "summary": "【2027丁未年总览】Dave全年运势、大运与化解五鬼凶星提醒",
    "description": (
        "✨ 2027 丁未年（属猪）全年整体运势总览\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "【凶星与化解】\n"
        "• 今年不犯太岁，但犯「五鬼凶星」，易因小人破财、引发官司是非或意外伤害。\n"
        "• 建议：可做化解凶星（方式与拜太岁相近）；正月可佩戴「化凶星手绳」（注意与化太岁手绳不同）。\n\n"
        "【流年格局】\n"
        "• 2027 丁未流年对应壬申日格（水），呈「正财、正官」格局，有财有官，整体事业运势很好。\n\n"
        "【大运提示（2024–2033 丁巳大运）】\n"
        "• 财星旺盛：易「贪财坏印」，需重点关注长辈身体健康。\n"
        "• 财生官：易引发口舌是非甚至官非，日常需注意合规与沟通。\n"
        "• 印旺：亦会克及自身身体，注意劳逸结合。\n\n"
        "【体质与健康】\n"
        "• 八字缺火，对应心脏及心血管功能。\n"
        "• 全年务必少喝酒，定期关注心血管相关指标（如低密度脂蛋白等）。"
    ),
}

MONTHLY_EVENTS = [
    {
        "month_num": 1,
        "lunar_label": "正月",
        "attribute": "食神月",
        "lunar_first_day": "2027-02-06（周六，春节）",
        "reminder_date": "20270205",
        "fortune": "食神月，运势向好，口福运多、应酬也多。",
        "yi": [
            "可佩戴「化凶星手绳」（注意与化太岁手绳不同）",
            "关注心脏及心血管功能，定期留意低密度脂蛋白等指标",
        ],
        "ji": [
            "少喝酒（应酬多更需严格节制）",
            "不参加白事",
            "尽量不要探望病人",
            "少接触属蛇的人",
            "东面尽量不去",
        ],
    },
    {
        "month_num": 2,
        "lunar_label": "二月",
        "attribute": "伤官月",
        "lunar_first_day": "2027-03-08（周一）",
        "reminder_date": "20270307",
        "fortune": "伤官月，容易引发口舌是非，甚至官非。",
        "yi": [
            "适合佩戴「茶晶」",
            "日常谨言慎行，远离是非争执与合规纠纷",
        ],
        "ji": [
            "绿色衣服少穿",
            "格子衣服少穿",
            "西面尽量不去",
        ],
    },
    {
        "month_num": 3,
        "lunar_label": "三月",
        "attribute": "七杀月",
        "lunar_first_day": "2027-04-07（周三）",
        "reminder_date": "20270406",
        "fortune": "七杀月，需注意规避各类风险与压力。",
        "yi": [
            "适合佩戴「木质手饰（首饰）」",
        ],
        "ji": [
            "西面尽量不去",
            "少接触属龙的人",
        ],
    },
    {
        "month_num": 4,
        "lunar_label": "四月",
        "attribute": "财运旺月",
        "lunar_first_day": "2027-05-06（周四）",
        "reminder_date": "20270505",
        "fortune": "财运旺盛，正财、偏财都很旺。",
        "yi": [
            "适合佩戴「木质手饰（首饰）」",
            "多关心长辈身体健康",
        ],
        "ji": [
            "北面尽量不去",
        ],
    },
    {
        "month_num": 5,
        "lunar_label": "五月",
        "attribute": "偏财旺月",
        "lunar_first_day": "2027-06-05（周六）",
        "reminder_date": "20270604",
        "fortune": "偏财很旺。",
        "yi": [
            "把握偏财机会，保持稳健作息与情绪平和",
        ],
        "ji": [
            "少喝酒",
            "西面尽量不去",
            "少接触属猴的人",
        ],
    },
    {
        "month_num": 6,
        "lunar_label": "六月",
        "attribute": "事业财运上升·身弱月",
        "lunar_first_day": "2027-07-04（周日）",
        "reminder_date": "20270703",
        "fortune": "整体事业运、财运上升，但自身身体偏弱，容易遇小关口。",
        "yi": [
            "顺势推进事业与财务，同时加强休息与身体调养",
        ],
        "ji": [
            "少喝酒",
            "少接触属蛇的人",
            "北面尽量不去",
        ],
    },
    {
        "month_num": 7,
        "lunar_label": "七月",
        "attribute": "七杀月",
        "lunar_first_day": "2027-08-02（周一）",
        "reminder_date": "20270801",
        "fortune": "七杀月，需注意规避风险。",
        "yi": [
            "可佩戴「木质手饰（首饰）」",
        ],
        "ji": [
            "不要探望病人",
            "西北方向尽量不去",
            "少接触属猴的人",
        ],
    },
    {
        "month_num": 8,
        "lunar_label": "八月",
        "attribute": "正印正官月",
        "lunar_first_day": "2027-09-01（周三）",
        "reminder_date": "20270831",
        "fortune": "正印正官月，对事业有利；但容易破财。",
        "yi": [
            "专注事业推进与职场发展",
            "财务上以稳健防守为主",
        ],
        "ji": [
            "投资方面务必谨慎（容易破财）",
            "西面尽量不去",
        ],
    },
    {
        "month_num": 9,
        "lunar_label": "九月",
        "attribute": "生日月",
        "lunar_first_day": "2027-09-30（周四）",
        "reminder_date": "20270929",
        "fortune": "生日月，生日前后需多加注意。",
        "yi": [
            "生日前后尽量早点回家（早归）",
            "适合佩戴「茶晶」",
        ],
        "ji": [
            "生日不建议大办宴席",
            "少喝酒",
            "西北方向尽量不去",
            "少接触属蛇的人",
        ],
    },
    {
        "month_num": 10,
        "lunar_label": "十月",
        "attribute": "劫财月",
        "lunar_first_day": "2027-10-29（周五）",
        "reminder_date": "20271028",
        "fortune": "劫财月，不宜投资；对家人及长辈身体有一定影响。",
        "yi": [
            "可烧香、拜佛祈福",
            "多关注家人及长辈身体健康",
        ],
        "ji": [
            "不要投资风险类公司或理财产品",
            "少接触属蛇的人",
            "北面尽量不去",
        ],
    },
    {
        "month_num": 11,
        "lunar_label": "十一月",
        "attribute": "劫财月",
        "lunar_first_day": "2027-11-28（周日）",
        "reminder_date": "20271127",
        "fortune": "连续第二个月劫财月，容易破财。",
        "yi": [
            "适合主动花钱、添置物品（主动消费以应破财之象）",
            "适合佩戴「木质手饰（首饰）」",
            "注意长辈身体健康",
        ],
        "ji": [
            "北面尽量不去",
            "少接触属猴的人",
        ],
    },
    {
        "month_num": 12,
        "lunar_label": "十二月",
        "attribute": "犯七杀·事业小人月",
        "lunar_first_day": "2027-12-28（周二）",
        "reminder_date": "20271227",
        "fortune": "有点犯七杀，事业内容易犯小人。",
        "yi": [
            "可佩戴「茶晶」",
            "职场与事业内多加留心防范小人",
            "外出注意交通安全",
        ],
        "ji": [
            "严防出行安全隐患",
            "西面尽量不去",
            "少接触属蛇的人",
        ],
    },
]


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
    max_bytes = limit

    for ch in line:
        ch_bytes = len(ch.encode("utf-8"))
        if current_bytes + ch_bytes > max_bytes:
            chunks.append(current)
            current = " " + ch
            current_bytes = 1 + ch_bytes
            max_bytes = limit
        else:
            current += ch
            current_bytes += ch_bytes

    if current:
        chunks.append(current)
    return "\r\n".join(chunks)


def build_monthly_description(m: dict) -> str:
    yi_lines = "\n".join(f"• {item}" for item in m["yi"])
    ji_lines = "\n".join(f"• {item}" for item in m["ji"])
    return (
        f"📅 明日为 2027 丁未年农历{m['lunar_label']}初一（公历 {m['lunar_first_day']}）\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"【当月属性】{m['attribute']}\n"
        f"【运势概况】{m['fortune']}\n\n"
        f"✅ 宜 / 建议活动与佩戴：\n{yi_lines}\n\n"
        f"⚠️ 忌 / 规避事项、方位与生肖：\n{ji_lines}\n\n"
        f"💡 全年常驻提醒：2027 犯五鬼凶星，少喝酒护心血管，多关心长辈健康。"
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


def generate_ics() -> str:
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

    # 1. 全年总览事件
    lines.extend(
        build_vevent(
            uid=ANNUAL_EVENT["uid"],
            dtstamp=dtstamp,
            date_str=ANNUAL_EVENT["date"],
            start_time=ANNUAL_EVENT["start_time"],
            end_time=ANNUAL_EVENT["end_time"],
            summary=ANNUAL_EVENT["summary"],
            description=ANNUAL_EVENT["description"],
        )
    )

    # 2. 12 个农历月度提醒事件（农历初一前一天 09:00-09:30）
    for m in MONTHLY_EVENTS:
        uid = f"dave-lunar-fortune-2027-m{m['month_num']:02d}@personal-calendar"
        summary = f"【明日农历{m['lunar_label']}初一·{m['attribute']}】Dave当月运势与宜忌提醒"
        description = build_monthly_description(m)
        lines.extend(
            build_vevent(
                uid=uid,
                dtstamp=dtstamp,
                date_str=m["reminder_date"],
                start_time="090000",
                end_time="093000",
                summary=summary,
                description=description,
            )
        )

    lines.append("END:VCALENDAR")
    folded = [fold_line(line) for line in lines]
    return "\r\n".join(folded) + "\r\n"


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    out_path = root / "docs" / "lunar-fortune-2027.ics"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ics_content = generate_ics()
    out_path.write_bytes(ics_content.encode("utf-8"))
    print(f"Generated {out_path} ({len(ics_content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
