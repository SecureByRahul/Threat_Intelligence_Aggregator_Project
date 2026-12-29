import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "modules"))

from loader import load_feeds
from normalizer import normalize
from correlator import correlate
from blocklist import generate
from reporter import build_report

def main():
    print("[1] Loading feeds")
    feeds = load_feeds()

    print("[2] Parsing and normalizing")
    records = normalize(feeds)
    Path("output").mkdir(exist_ok=True)
    Path("output/normalized_iocs.json").write_text(
        json.dumps(records, indent=2), encoding="utf-8")

    print("[3] Correlating")
    results = correlate(records)

    print("[4] Generating blocklists")
    generate(results)

    print("[5] Writing report")
    report = build_report(feeds, results)
    Path("output/ti_report.txt").write_text(report, encoding="utf-8")

    print("Done. Check the output folder.")

if __name__ == "__main__":
    main()