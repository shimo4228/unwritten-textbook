#!/usr/bin/env python3
"""学習者の設定のうち、道具が読むもの。

いま読むのは時間帯だけ。learner/profile.md の「- 時間帯　Asia/Tokyo」の行から取り、
行が無ければ Asia/Tokyo とする。日付を数える道具（recall.py、ledger.py、questions.py）が使う。
"""

from __future__ import annotations

import json
import re
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "learner" / "profile.md"
DEFAULT_TZ = "Asia/Tokyo"
LABELS = ROOT / "learner" / "labels.json"


def _time_zone_keys() -> tuple[str, ...]:
    """時間帯の行の頭の言い方。学習者の言語の形（learner/labels.json）、日本語、英語。"""
    keys = ["時間帯", "Time zone"]
    try:
        own = json.loads(LABELS.read_text(encoding="utf-8")).get("profile", {}).get("time_zone")
    except (OSError, ValueError):
        own = None
    if own and own not in keys:
        keys.insert(0, own)
    return tuple(keys)


TZ_LINE = re.compile(r"^- (?:" + "|".join(re.escape(k) for k in _time_zone_keys()) + r")[　 :：]+(\S+)", re.M)


def tz_name(profile: Path = PROFILE) -> str:
    """設定の時間帯の名前（例 Asia/Tokyo）。設定が無いか読めなければ DEFAULT_TZ。"""
    try:
        m = TZ_LINE.search(profile.read_text(encoding="utf-8"))
    except OSError:
        return DEFAULT_TZ
    if not m:
        return DEFAULT_TZ
    try:
        ZoneInfo(m.group(1))
    except Exception:
        raise SystemExit(f"learner/profile.md の時間帯が読めません: {m.group(1)}（例 Asia/Tokyo、Europe/Berlin）")
    return m.group(1)


def today(profile: Path = PROFILE) -> date:
    """学習者の時間帯での今日の日付。"""
    return datetime.now(ZoneInfo(tz_name(profile))).date()
