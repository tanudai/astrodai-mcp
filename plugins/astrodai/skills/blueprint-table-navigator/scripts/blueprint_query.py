#!/usr/bin/env python3
"""Deterministic query and conversion helper for Astrodai @CODE / CODE| blueprint files."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

YOGA_KEY: dict[int, tuple[str, dict[int, str]]] = {
    1: (
        "Pancha Mahapurusha",
        {0: "Hamsa", 1: "Malavya", 2: "Bhadra", 3: "Ruchaka", 4: "Sasa"},
    ),
    2: (
        "Solar (Surya)",
        {0: "Ubhayachari", 1: "Vesi", 2: "Vosi", 3: "Nipuna (Budha-Aditya)"},
    ),
    3: (
        "Lunar (Chandra)",
        {
            0: "Durudhura",
            1: "Sunapha",
            2: "Anapha",
            3: "Kemadruma",
            4: "Chandra-Mangala",
            5: "Gaja-Kesari",
            6: "Adhi",
        },
    ),
    4: (
        "Nabhasa",
        {
            0: "Rajju", 1: "Musala", 2: "Nala", 3: "Maala", 4: "Sarpa", 5: "Gola",
            6: "Yuga", 7: "Shoola", 8: "Kedara", 9: "Pasa", 10: "Daama", 11: "Veena",
            12: "Gada", 13: "Sakata", 14: "Vihaga", 15: "Sringataka", 16: "Hala",
            17: "Vajra", 18: "Yava", 19: "Kamala", 20: "Vaapi", 21: "Yupa", 22: "Ishu",
            23: "Shakti", 24: "Danda", 25: "Nauka", 26: "Koota", 27: "Chhatra",
            28: "Chaapa", 29: "Ardha-chandra", 30: "Chakra", 31: "Samudra",
        },
    ),
    5: (
        "Other named yogas",
        {
            0: "Subha", 1: "Asubha", 2: "Guru-Mangala", 3: "Amala", 4: "Parvata",
            5: "Kahala", 6: "Kahala", 7: "Chaamara", 8: "Chaamara", 9: "Sankha",
            10: "Sankha", 11: "Bheri", 12: "Bheri", 13: "Mridanga", 14: "Sreenatha",
            15: "Matsya", 16: "Koorma", 17: "Khadga", 18: "Kusuma", 19: "Kalanidhi",
            20: "Kalpadruma", 21: "Lagnaadhi", 22: "Kulavardhana", 23: "Go",
            24: "Vidyut", 25: "Chaapa", 26: "Pushkala", 27: "Makuta", 28: "Jaya",
            29: "Harsha", 30: "Sarala", 31: "Vimala", 32: "Tapaswi", 33: "Tapaswi",
            34: "Sadhu", 35: "Hari", 36: "Hara", 37: "Brahma", 38: "Brahma",
            39: "Vishnu", 40: "Siva", 41: "Trilochana", 42: "Gouri", 43: "Chandika",
            44: "Lakshmi", 45: "Saarada", 46: "Bhaarathi", 47: "Bhaarathi",
            48: "Bhaarathi", 49: "Saraswati", 50: "Amsavatara", 51: "Devendra",
            52: "Indra", 53: "Ravi", 54: "Bhaaskara", 55: "Vasumati", 56: "Gandharva",
        },
    ),
    6: (
        "Raja",
        {
            0: "Yogakaraka", 1: "Raja (lagna lord and 9th lord)",
            2: "Dharma-Karmadhipati", 3: "Raja (kendra and trine lords)",
            4: "Jaimini Raja (AK and PK)", 5: "Jaimini Raja (AK and PiK)",
            6: "Raja (lagna, Hora and Ghati lagna)", 7: "Raja (lagna and Ghati lagna)",
            8: "Raja (lagna and Hora lagna)", 9: "Raja (AK and 9th lord)",
            10: "Jaimini Raja (benefic argala)",
            11: "Raja (benefics in kendras, malefics in 3-6-11)",
            12: "Raja (strong lagna lord, debilitated dusthana lord)",
            13: "Raja (5th lord in a kendra)",
            14: "Raja (5th and 9th lords, lagna aspected)",
            15: "Raja (5th and 9th lords)",
            16: "Raja (four or more exalted or moolatrikona planets)",
            17: "Viparita Raja: Harsha type", 18: "Viparita Raja: Sarala type",
            19: "Viparita Raja: Vimala type", 20: "Viparita Raja (6th, 8th and 12th lords)",
            21: "Viparita Raja (6th and 8th lords)", 22: "Viparita Raja (6th and 12th lords)",
            23: "Viparita Raja (8th and 12th lords)", 24: "Varga Raja",
        },
    ),
    7: (
        "Raja-sambandha (Jaimini status)",
        {
            0: "Amatyakaraka linked to the 10th lord",
            1: "Lagna lord linked to the 10th lord",
            2: "Atmakaraka with Amatyakaraka",
            3: "Amatyakaraka exalted or in its own sign",
            4: "Amatyakaraka in a kendra",
            5: "Atmakaraka and Amatyakaraka in kendra or trine from each other",
            6: "Malefics in 3rd and 6th from lagna, AL, and AK",
            7: "Strong AK in kendra or trine, aspected by 9th lord",
            8: "AK owning Moon sign, in lagna, with benefics",
            9: "AK in 5th, 7th, 9th or 10th with benefics",
            10: "AK in 9th with a special lagna in lagna",
            11: "Lagna lord in 10th and 10th lord in lagna (exchange)",
            12: "Moon and Venus in 5th from AK",
            13: "5th lord with AK in kendra or trine",
            14: "Lagna lord with 5th lord in kendra or trine",
        },
    ),
    8: ("Dhana (wealth)", {}),
    9: (
        "Daridra (financial strain)",
        {
            0: "Lagna lord in 12th and 12th lord in lagna, with maraka link",
            1: "Lagna lord in 6th and 6th lord in lagna, with maraka link",
            2: "Lagna lord in 8th with maraka link and Ketu in lagna or with Moon",
            3: "Afflicted lagna lord in dusthana with weak 2nd lord",
            4: "5th lord in 6th and 9th lord in 12th, with maraka link",
            5: "Two or more malefics in maraka lagna without 9th or 10th lord",
        },
    ),
    10: (
        "Parivraja (renunciation)",
        {
            0: "Moon and Saturn together in Arudha lagna",
            1: "Moon and Saturn together, aspecting Arudha lagna",
            2: "10th lord in kendra or trine in a sign holding 5+ planets",
            3: "Lagna > 27 deg with benefics, Jupiter in kendra or trine",
            4: "Moon in Saturn signs in D-3, aspected by Mars and Saturn",
            5: "Moon in Mars sign in D-9, aspected by Saturn",
            6: "Moon sign lord aspected only by Saturn",
        },
    ),
}

SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]


def cmd_index(path: Path) -> int:
    headers: dict[str, tuple[int, str]] = {}
    counts: dict[str, int] = {}
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for lineno, raw in enumerate(fh, start=1):
            line = raw.rstrip("\n")
            if line.startswith("@"):
                code = line[1:].split(maxsplit=1)[0].strip()
                headers.setdefault(code, (lineno, line))
            elif "|" in line:
                code = line.split("|", 1)[0].strip()
                if code and code.replace("_", "").isalnum():
                    counts[code] = counts.get(code, 0) + 1
    if not headers and not counts:
        print("No @CODE headers or CODE| rows found.")
        return 1
    all_codes = sorted(set(headers) | set(counts), key=lambda c: headers.get(c, (999999, ""))[0])
    for code in all_codes:
        lineno, hdr = headers.get(code, (0, f"@{code}"))
        print(f"{code:8s} | rows={counts.get(code, 0):5d} | line={lineno:6d} | {hdr[:100]}")
    return 0


def cmd_query(path: Path, tables: list[str], filt: str | None, limit: int) -> int:
    wanted = {t.upper() for t in tables}
    pattern = re.compile(filt, re.IGNORECASE) if filt else None
    matched = 0
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for lineno, raw in enumerate(fh, start=1):
            line = raw.rstrip("\n")
            if line.startswith("@"):
                code = line[1:].split(maxsplit=1)[0].strip().upper()
                if code in wanted:
                    print(f"[line {lineno}] {line}")
            elif "|" in line:
                code, _ = line.split("|", 1)
                if code.strip().upper() in wanted:
                    if pattern is None or pattern.search(line):
                        print(f"[line {lineno}] {line}")
                        matched += 1
                        if matched >= limit:
                            print(f"... truncated at --limit {limit}")
                            break
    if matched == 0:
        print(f"No matching rows for tables={sorted(wanted)} filter={filt!r}.")
    return 0


def cmd_yoga(expr: str) -> int:
    parts = expr.strip().split()
    if len(parts) < 2:
        print("Usage: yoga '<category> <index> [varga] [givers...]'")
        return 1
    cat = int(parts[0])
    idx = int(parts[1])
    varga = parts[2] if len(parts) > 2 else "?"
    givers = " ".join(parts[3:]) if len(parts) > 3 else ""
    cat_name, mapping = YOGA_KEY.get(cat, ("Unknown", {}))
    if cat == 8 and idx not in mapping:
        sign = SIGNS[idx % 12]
        kind = "planets in 5th and 11th" if idx < 12 else "lagna lord linked to wealth planets"
        yoga_name = f"{sign} lagna: {kind}"
    else:
        yoga_name = mapping.get(idx, f"Unknown index {idx}")
    print(f"Category {cat} ({cat_name}) | Index {idx}: {yoga_name} | Varga: {varga} | Givers: {givers}")
    return 0


def parse_offset(offset_str: str) -> dt.timedelta:
    m = re.fullmatch(r"([+-])(\d{2}):(\d{2})", offset_str.strip())
    if not m:
        raise ValueError(f"Invalid UTC offset {offset_str!r}; expected format like +05:30 or -04:00")
    sign = 1 if m.group(1) == "+" else -1
    return sign * dt.timedelta(hours=int(m.group(2)), minutes=int(m.group(3)))


def cmd_jd(jd_val: float, offset_str: str) -> int:
    epoch = dt.datetime(1970, 1, 1, 0, 0, 0, tzinfo=dt.timezone.utc)
    ut_dt = epoch + dt.timedelta(days=jd_val - 2440587.5)
    offset = parse_offset(offset_str)
    local_dt = ut_dt + offset
    print(f"JD {jd_val} -> UT: {ut_dt.strftime('%Y-%m-%d %H:%M:%S')} | Local (UTC{offset_str}): {local_dt.strftime('%Y-%m-%d %H:%M:%S')}")
    return 0


def cmd_dasha(path: Path, target_date: str) -> int:
    """Return VIM / VDOY1 rows whose start..end ISO date range covers target_date."""
    target = dt.date.fromisoformat(target_date)
    date_re = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
    matches = 0
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for lineno, raw in enumerate(fh, start=1):
            line = raw.rstrip("\n")
            if not (line.startswith("VIM|") or line.startswith("VDOY1|")):
                continue
            dates = date_re.findall(line)
            if len(dates) >= 2:
                start = dt.date.fromisoformat(dates[0])
                end = dt.date.fromisoformat(dates[1])
                if start <= target <= end:
                    print(f"[line {lineno}] {line}")
                    matches += 1
    if matches == 0:
        print(f"No VIM/VDOY1 rows covering {target_date}.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Query Astrodai @CODE / CODE| blueprint files.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_idx = sub.add_parser("index", help="List @CODE tables and row counts")
    p_idx.add_argument("file", type=Path)

    p_q = sub.add_parser("query", help="Extract CODE| rows for given tables")
    p_q.add_argument("file", type=Path)
    p_q.add_argument("--tables", nargs="+", required=True)
    p_q.add_argument("--filter", default=None)
    p_q.add_argument("--limit", type=int, default=200)

    p_y = sub.add_parser("yoga", help="Decode AY1/CD* yoga row")
    p_y.add_argument("expr")

    p_jd = sub.add_parser("jd", help="Convert Julian Date (UT) to local calendar date")
    p_jd.add_argument("jd", type=float)
    p_jd.add_argument("--offset", default="+00:00")

    p_d = sub.add_parser("dasha", help="Find VIM/VDOY1 rows active on YYYY-MM-DD")
    p_d.add_argument("file", type=Path)
    p_d.add_argument("--date", required=True, help="Target date YYYY-MM-DD")

    args = parser.parse_args()
    if args.cmd == "index":
        return cmd_index(args.file)
    if args.cmd == "query":
        return cmd_query(args.file, args.tables, args.filter, args.limit)
    if args.cmd == "yoga":
        return cmd_yoga(args.expr)
    if args.cmd == "jd":
        return cmd_jd(args.jd, args.offset)
    if args.cmd == "dasha":
        return cmd_dasha(args.file, args.date)
    return 1


if __name__ == "__main__":
    sys.exit(main())
