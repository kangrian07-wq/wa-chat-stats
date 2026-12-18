#!/usr/bin/env python3
"""Parse a WhatsApp chat export into CSV + simple statistics, locally.

Export from WhatsApp (chat > More > Export chat, without media), then:

    python3 wa_chat_stats.py "WhatsApp Chat with Ani.txt"
    python3 wa_chat_stats.py chat.txt --csv messages.csv

Nothing leaves your machine: pure standard library, no network.
Supports Android (12/31/26, 9:41 PM - Name: text) and iOS
([31/12/26, 21.41.00] Name: text) export formats, including
multi-line messages and system notices.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter

ANDROID = re.compile(
    r"^(\d{1,2}/\d{1,2}/\d{2,4}),\s+(\d{1,2}[.:]\d{2}(?:[.:]\d{2})?(?:\s?[AP]M)?)"
    r"\s+-\s+(.*)$")
IOS = re.compile(
    r"^\[(\d{1,2}/\d{1,2}/\d{2,4}),\s+(\d{1,2}[.:]\d{2}(?:[.:]\d{2})?(?:\s?[AP]M)?)\]"
    r"\s+(.*)$")


def parse(text):
    messages = []
    for line in text.splitlines():
        m = ANDROID.match(line) or IOS.match(line)
        if m:
            date, time, rest = m.groups()
            if ": " in rest:
                sender, body = rest.split(": ", 1)
                kind = "message"
            else:
                sender, body, kind = "", rest, "system"
            messages.append({"date": date, "time": time, "sender": sender,
                             "kind": kind, "text": body})
        elif messages:
            messages[-1]["text"] += "\n" + line
    return messages


def summarise(messages):
    real = [m for m in messages if m["kind"] == "message"]
    per_sender = Counter(m["sender"] for m in real)
    words = Counter(m["sender"] for m in real for _ in m["text"].split())
    media = sum(1 for m in real if "media omitted" in m["text"].lower()
                or "<media" in m["text"].lower())
    return {
        "total_messages": len(real),
        "system_notices": len(messages) - len(real),
        "media_omitted": media,
        "per_sender": dict(per_sender.most_common()),
        "words_per_sender": dict(words.most_common()),
        "first": real[0]["date"] if real else None,
        "last": real[-1]["date"] if real else None,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("export", help="WhatsApp exported .txt file")
    ap.add_argument("--csv", help="also write all messages to this CSV")
    args = ap.parse_args(argv)
    with open(args.export, encoding="utf-8-sig") as fh:
        messages = parse(fh.read())
    if not messages:
        print("error: no messages recognised; is this a WhatsApp export?",
              file=sys.stderr)
        return 1
    print(json.dumps(summarise(messages), indent=2, ensure_ascii=False))
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(
                fh, fieldnames=["date", "time", "sender", "kind", "text"])
            writer.writeheader()
            writer.writerows(messages)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
