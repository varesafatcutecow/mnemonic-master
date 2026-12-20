#!/usr/bin/env python3
"""助记大 Skill 的 SM-2 间隔复习脚本（仅用 Python 标准库）。"""

import argparse
import json
import os
import sys
from datetime import date, timedelta

DEFAULT_LIBRARY = "助记词库.json"
RESULT_Q = {
    "known": 4,
    "fuzzy": 3,
    "unknown": 1,
    "认识": 4,
    "模糊": 3,
    "不认识": 1,
    # 日本語
    "覚えた": 4,
    "うろ覚え": 3,
    "忘れた": 1,
    # 한국어
    "기억남": 4,
    "가물가물": 3,
    "모름": 1,
    # Français
    "je sais": 4,
    "flou": 3,
    "oublié": 1,
    # Deutsch
    "gewusst": 4,
    "unsicher": 3,
    "vergessen": 1,
    # Español
    "lo sé": 4,
    "dudoso": 3,
    "no lo sé": 1,
    # Русский
    "знаю": 4,
    "сомневаюсь": 3,
    "не знаю": 1,
}


def today():
    return date.today()


def load(path):
    if not os.path.exists(path):
        return {"version": 1, "cards": []}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("cards", [])
    return data


def save(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def find(data, card_id):
    for card in data["cards"]:
        if card["id"] == card_id:
            return card
    return None


def make_id(word):
    slug = "".join(ch if ch.isalnum() else "-" for ch in word.strip().lower())
    return "-".join(part for part in slug.split("-") if part)


def out(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def cmd_add(args, data, path):
    word = args.word.strip()
    if not word:
        die("--word 不能为空")
    card_id = args.id or make_id(word)
    if find(data, card_id):
        die(f"词条已存在：{card_id}。用 update 修改，或用 --id 指定新的 id")
    t = today()
    card = {
        "id": card_id,
        "word": word,
        "ipa": args.ipa or "",
        "meaning": args.meaning.strip(),
        "mnemonic": args.mnemonic or "",
        "created": t.isoformat(),
        "reps": 1,              # 本次学习视为第 1 次成功接触（1 天后首次复习）
        "interval": 1,
        "ef": 2.5,
        "due": (t + timedelta(days=1)).isoformat(),
        "last": None,
        "lapses": 0,
        "streak_fail": 0,
    }
    data["cards"].append(card)
    save(path, data)
    out({"card": card, "message": f"已入库，下次复习 {card['due']}"})


def cmd_due(args, data, path):
    t = today().isoformat()
    due = [
        {k: c.get(k) for k in ("id", "word", "ipa", "due", "streak_fail")}
        for c in data["cards"]
        if c.get("due", "") <= t
    ]
    due.sort(key=lambda c: c["due"])
    out({"today": t, "count": len(due), "due": due})


def cmd_grade(args, data, path):
    card = find(data, args.id)
    if not card:
        die(f"找不到词条：{args.id}")
    key = args.result.strip().lower()
    if key not in RESULT_Q:
        die("--result 只能是 known/fuzzy/unknown、认识/模糊/不认识 或八国语言对应词")
    q = RESULT_Q[key]
    t = today()
    if q >= 3:
        if card["reps"] == 0:
            interval = 1
        elif card["reps"] == 1:
            interval = 6
        else:
            interval = max(1, round(card["interval"] * card["ef"]))
        card["reps"] += 1
        card["interval"] = interval
        card["streak_fail"] = 0
        card["due"] = (t + timedelta(days=interval)).isoformat()
    else:
        card["reps"] = 0
        card["interval"] = 0
        card["lapses"] = card.get("lapses", 0) + 1
        card["streak_fail"] = card.get("streak_fail", 0) + 1
        card["due"] = t.isoformat()
    card["ef"] = round(max(1.3, card["ef"] + (0.1 - (5 - q) * (0.08 + 0.02 * (5 - q)))), 4)
    card["last"] = t.isoformat()
    save(path, data)
    out({
        "card": card,
        "leech": card["streak_fail"] >= 3,
        "message": f"下次复习 {card['due']}" + ("；连续 3 次没记住，建议重做助记" if card["streak_fail"] >= 3 else ""),
    })


def cmd_update(args, data, path):
    card = find(data, args.id)
    if not card:
        die(f"找不到词条：{args.id}")
    changed = False
    for field in ("ipa", "meaning", "mnemonic"):
        value = getattr(args, field)
        if value is not None:
            card[field] = value
            changed = True
    if not changed:
        die("至少提供 --ipa、--meaning、--mnemonic 之一")
    card["streak_fail"] = 0
    card["due"] = today().isoformat()
    save(path, data)
    out({"card": card, "message": "助记已更新，今天重新复习一次"})


def cmd_stats(args, data, path):
    cards = data["cards"]
    t = today().isoformat()
    out({
        "total": len(cards),
        "due_today": sum(1 for c in cards if c.get("due", "") <= t),
        "leeches": [c["id"] for c in cards if c.get("streak_fail", 0) >= 3],
        "avg_ef": round(sum(c.get("ef", 2.5) for c in cards) / len(cards), 3) if cards else None,
        "library": os.path.abspath(path),
    })


def die(message):
    out({"error": message})
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="助记大 Skill 的 SM-2 间隔复习")
    parser.add_argument("--library", default=DEFAULT_LIBRARY, help="词库 JSON 路径（默认 ./助记词库.json）")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add")
    p.add_argument("--word", required=True)
    p.add_argument("--meaning", required=True)
    p.add_argument("--ipa")
    p.add_argument("--mnemonic")
    p.add_argument("--id")
    p.set_defaults(func=cmd_add)

    p = sub.add_parser("due")
    p.set_defaults(func=cmd_due)

    p = sub.add_parser("grade")
    p.add_argument("--id", required=True)
    p.add_argument("--result", required=True)
    p.set_defaults(func=cmd_grade)

    p = sub.add_parser("update")
    p.add_argument("--id", required=True)
    p.add_argument("--ipa")
    p.add_argument("--meaning")
    p.add_argument("--mnemonic")
    p.set_defaults(func=cmd_update)

    p = sub.add_parser("stats")
    p.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    data = load(args.library)
    args.func(args, data, args.library)


if __name__ == "__main__":
    main()
