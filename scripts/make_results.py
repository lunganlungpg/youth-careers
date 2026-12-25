"""Recompute results/ (consistency checks, reference values for R and Kotlin) and the page data.

    python scripts/make_results.py
"""

import csv
import json
import re
from pathlib import Path

import youthcareers as ys

ROOT = Path(__file__).resolve().parents[1]
C = ys.load_claims()


def v(key):
    return ys.value(C, key)


def checks():
    """Rows: check, worked out, reported, unit, reading."""
    low, high = ys.difference(v("fast_genz") / 100, C["fast_genz"]["n"],
                              v("fast_mill") / 100, C["fast_mill"]["n"])
    return [
        ("Jobs created minus displaced", f"{v('jobs_created') - v('jobs_displaced'):.0f}",
         f"{v('jobs_net'):.0f}", "million jobs", "agrees"),
        ("Employment covered by the forecast, from 89 million = 6%", f"{v('jobs_net') / 60:.1f}",
         "", "billion jobs", "derived"),
        ("Fall in employers who look at degrees first, 45% to 23%", f"{100 * (1 - 23 / 45):.0f}",
         "", "% less, or 22 points", "derived"),
        ("Hybrid or no preference among young Indians",
         f"{100 - v('office_full') - v('remote_full'):.0f}", "", "%", "100 minus 51 minus 13"),
        ("Gen Z minus Millennials who prefer fast promotions",
         f"{100 * low:.1f} to {100 * high:.1f}", "", "points, 95% interval",
         "a real but small difference"),
        ("Revenue for each employee of an Indian capability centre",
         f"{v('gcc_revenue') / v('gcc_people') * 1000:,.0f}", "", "US$ a year", "derived"),
        ("Median pay of US electricians compared with all jobs",
         f"{100 * (v('pay_electrician') / v('pay_all') - 1):.0f}", "", "% more", "derived"),
    ]


def reference():
    """Rows: function, arguments separated by spaces, value."""
    rows = []

    def add(name, args, result):
        rows.append((name, " ".join(repr(float(x)) for x in args), repr(float(result))))

    add("net_jobs", (217, 128, 1500), ys.job_change(217, 128, 1500)[0])
    add("job_churn", (217, 128, 1500), ys.job_change(217, 128, 1500)[1])
    add("relative_gap", (100, 89.1, 100, 110), ys.relative_gap(100, 89.1, 100, 110))
    add("relative_gap", (50, 60, 80, 90), ys.relative_gap(50, 60, 80, 90))
    add("wilson_low", (0.65, 121), ys.wilson(0.65, 121)[0])
    add("wilson_low", (0.74, 1250), ys.wilson(0.74, 1250)[0])
    add("wilson_low", (0, 50), ys.wilson(0, 50)[0])
    add("wilson_low", (1, 50), ys.wilson(1, 50)[0])
    add("wilson_high", (0.65, 121), ys.wilson(0.65, 121)[1])
    add("wilson_high", (0.74, 1250), ys.wilson(0.74, 1250)[1])
    add("wilson_high", (0, 50), ys.wilson(0, 50)[1])
    add("wilson_high", (1, 50), ys.wilson(1, 50)[1])
    add("difference_low", (0.34, 14384, 0.3, 8211), ys.difference(0.34, 14384, 0.3, 8211)[0])
    add("difference_low", (0.6, 40, 0.5, 30), ys.difference(0.6, 40, 0.5, 30)[0])
    add("difference_high", (0.34, 14384, 0.3, 8211), ys.difference(0.34, 14384, 0.3, 8211)[1])
    add("difference_high", (0.6, 40, 0.5, 30), ys.difference(0.6, 40, 0.5, 30)[1])
    return rows


def write(name, header, rows):
    path = ROOT / "results" / name
    with open(path, "w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def embed():
    """Put the claims into docs/index.html, which must work as a single file."""
    keep = ("id", "topic", "region", "group", "metric", "value", "low", "high", "unit", "period",
            "n", "source", "check", "check_url", "note")
    data = [{k: r[k] for k in keep if r[k] not in ("", None)} for r in C.values()]
    text = ",\n".join(json.dumps(d, ensure_ascii=False) for d in data).replace("</", "<\\/")
    path = ROOT / "docs" / "index.html"
    page = path.read_text(encoding="utf-8")
    page, found = re.subn(r"/\*claims\*/.*?/\*end\*/", lambda _: f"/*claims*/[{text}]/*end*/", page,
                          count=1, flags=re.S)
    if not found:
        raise SystemExit("docs/index.html has no place for the claims")
    path.write_text(page, encoding="utf-8")
    print(f"docs/index.html: {len(data)} claims")


if __name__ == "__main__":
    write("checks.csv", ("check", "worked_out", "reported", "unit", "reading"), checks())
    write("reference.csv", ("function", "arguments", "value"), reference())
    embed()
