import csv
from datetime import datetime
import requests

HEADERS = ["Week", "Date", "Visitor", "VisitorScore", "Home", "HomeScore", "OT"]
OUT_PATH = "nfl_2023_scores_csv.csv"

API_TMPL = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?week={week}&year=2023&seasontype=2"
HEAD_REQ = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def mmddyyyy(iso_dt: str) -> str:
    try:
        dt = datetime.fromisoformat(iso_dt.replace("Z", "+00:00"))
        return dt.strftime("%m/%d/%Y")
    except Exception:
        return ""

def went_ot(comp) -> bool:
    status = comp.get("status", {}) or {}
    detail = (status.get("type", {}) or {}).get("detail", "") or ""
    if "OT" in detail.upper():
        return True
    try:
        return int(status.get("period", 0)) > 4
    except Exception:
        return False

def get_week_rows(week: int):
    url = API_TMPL.format(week=week)
    r = requests.get(url, headers=HEAD_REQ, timeout=20)
    r.raise_for_status()
    data = r.json()

    rows = []
    for ev in data.get("events", []):
        comps = ev.get("competitions", [])
        if not comps: 
            continue
        comp = comps[0]

        date_iso = ev.get("date", "") or comp.get("date", "")
        date_str = mmddyyyy(date_iso)

        competitors = comp.get("competitors", [])
        home = next((c for c in competitors if c.get("homeAway") == "home"), None)
        away = next((c for c in competitors if c.get("homeAway") == "away"), None)
        if not home or not away:
            continue

        home_name = (home.get("team", {}) or {}).get("displayName", "").strip()
        away_name = (away.get("team", {}) or {}).get("displayName", "").strip()
        home_score = str(home.get("score") or "")
        away_score = str(away.get("score") or "")
        ot_flag = "OT" if went_ot(comp) else ""

        rows.append({
            "Week": week,
            "Date": date_str,
            "Visitor": away_name,
            "VisitorScore": away_score,
            "Home": home_name,
            "HomeScore": home_score,
            "OT": ot_flag
        })

    rows.sort(key=lambda r: (r["Date"], r["Visitor"], r["Home"]))
    return rows

def main():
    all_rows = []
    for wk in range(1, 12):
        all_rows.extend(get_week_rows(wk))

    with open(OUT_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADERS)
        w.writeheader()
        for r in all_rows:
            w.writerow(r)

    print(f"Wrote {len(all_rows)} rows to {OUT_PATH}")

if __name__ == "__main__":
    main()
