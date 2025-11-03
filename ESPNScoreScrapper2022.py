#!/usr/bin/env python3
"""
Build NFL season (regular + postseason) scores CSV in the schema:
Week,Date,Visitor,VisitorScore,Home,HomeScore,OT

Default season: 2022 (postseason spans into 2026, which covers your 2022–2026 ask).
Uses **team abbreviations** (BUF, IND, SF, LA, KC, etc.).

Source: ESPN public scoreboard JSON
    https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard
We call it by week for a given season year:
    regular season (seasontype=2), postseason (seasontype=3)

Install:
    pip install requests pandas

Run (default 2022 season):
    python ESPNScoreScrapper2022.py --out scores_2022.csv

Or specify a season explicitly (e.g., 2024 or 2026):
    python ESPNScoreScrapper2022.py --season 2022 --out nfl_2022_scores_csv.csv
"""
import argparse
import sys
import time
from typing import Dict, List, Optional
import requests
import pandas as pd
from datetime import datetime, timezone

SCOREBOARD_URL = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "application/json,text/*;q=0.9",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.espn.com/"
}

ABBR_FIX = {
    "LAR": "LA",
    "WSH": "WAS",
}

def canon_abbr(abbr: str) -> str:
    return ABBR_FIX.get((abbr or "").upper(), (abbr or "").upper())

def fetch_week(year: int, seasontype: int, week: int) -> Optional[Dict]:
    params = {"dates": str(year), "seasontype": seasontype, "week": week}
    try:
        r = requests.get(SCOREBOARD_URL, params=params, headers=HEADERS, timeout=25)
        if r.status_code != 200:
            print(f"[warn] HTTP {r.status_code} for week {week} type {seasontype}", file=sys.stderr)
            return None
        return r.json()
    except Exception as e:
        print(f"[warn] fetch error week {week} type {seasontype}: {e}", file=sys.stderr)
        return None

def label_for_week(seasontype: int, week: int, payload: Optional[Dict]) -> str:
    if payload and isinstance(payload.get("week"), dict):
        txt = (payload["week"].get("text") or "").lower()
        if "wild" in txt: return "Wild Card"
        if "div" in txt: return "Divisional"
        if "conf" in txt: return "Conference"
        if "super" in txt: return "Super Bowl"
    if seasontype == 2:
        return f"Week {int(week)}"
    if seasontype == 3:
        return {1:"Wild Card", 2:"Divisional", 3:"Conference", 4:"Super Bowl"}.get(int(week), f"Post Week {int(week)}")
    return f"Week {int(week)}"

def parse_events_to_rows(year: int, seasontype: int, week: int, payload: Dict) -> List[Dict]:
    events = payload.get("events", []) or []
    rows: List[Dict] = []
    if not events:
        return rows

    label = label_for_week(seasontype, week, payload)

    for ev in events:
        comps = ev.get("competitions") or []
        if not comps:
            continue
        comp = comps[0]

        status = comp.get("status", {}).get("type", {})
        completed = bool(status.get("completed"))
        if not completed:
            continue

        date_iso = ev.get("date")
        try:
            dt = datetime.fromisoformat(date_iso.replace("Z", "+00:00")).astimezone(timezone.utc).date()
            date_str = dt.strftime("%m/%d/%Y")
        except Exception:
            date_str = (date_iso or "")[:10]

        home_abbr = visitor_abbr = ""
        home_score = visitor_score = ""

        for team_entry in comp.get("competitors", []):
            team = team_entry.get("team", {}) or {}
            abbr = canon_abbr(team.get("abbreviation") or "")
            score = team_entry.get("score", "")
            if team_entry.get("homeAway") == "home":
                home_abbr = abbr
                home_score = score
            elif team_entry.get("homeAway") == "away":
                visitor_abbr = abbr
                visitor_score = score

        ot = ""
        detail = (status.get("detail") or "").upper()
        period = comp.get("status", {}).get("period")
        if ("OT" in detail) or (isinstance(period, int) and period > 4):
            ot = "OT"

        rows.append({
            "Week": label,
            "Date": date_str,
            "Visitor": visitor_abbr,
            "VisitorScore": visitor_score,
            "Home": home_abbr,
            "HomeScore": home_score,
            "OT": ot
        })
    return rows

def build_season(year: int, out_path: str) -> int:
    all_rows: List[Dict] = []

    for wk in range(1, 12):  # regular season; overshoot safely
        payload = fetch_week(year, 2, wk)
        if not payload or not payload.get("events"):
            if wk > 18:
                break
            continue
        all_rows.extend(parse_events_to_rows(year, 2, wk, payload))
        time.sleep(0.2)

    # for wk in range(1, 6):   # postseason
    #     payload = fetch_week(year, 3, wk)
    #     if not payload or not payload.get("events"):
    #         continue
    #     all_rows.extend(parse_events_to_rows(year, 3, wk, payload))
    #     time.sleep(0.2)

    df = pd.DataFrame(all_rows, columns=["Week","Date","Visitor","VisitorScore","Home","HomeScore","OT"])
    if not df.empty:
        df["__sortdate"] = pd.to_datetime(df["Date"], format="%m/%d/%Y", errors="coerce")
        df.sort_values(["__sortdate", "Home"], inplace=True, kind="mergesort")
        df.drop(columns=["__sortdate"], inplace=True)
    df.to_csv(out_path, index=False, encoding="utf-8")
    return len(df)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--season", type=int, default=2022, help="Season year (default: 2022)")
    ap.add_argument("--out", default="nfl_2022_scores_csv.csv", help="Output CSV path")
    args = ap.parse_args()
    n = build_season(args.season, args.out)
    print(f"Wrote {n} rows to {args.out}")

if __name__ == "__main__":
    main()
