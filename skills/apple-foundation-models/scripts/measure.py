"""Summarize sanitized, single-inference measurements without network access."""
import argparse
from collections import Counter, defaultdict
import csv
import json
import math
from statistics import median

HEADER = ("variant", "device", "phase", "status", "input", "cached", "output",
          "ttft_ms", "decode_ms", "total_ms", "expert", "judge")
FAILURES = {"failed", "cancelled", "refused"}


def kappa(pairs):
    """Unweighted Cohen's kappa for paired categorical ratings."""
    n = len(pairs)
    if not n:
        return None
    human, model = (Counter(column) for column in zip(*pairs))
    expected = sum(count * model[key] for key, count in human.items()) / (n * n)
    observed = sum(a == b for a, b in pairs) / n
    return (observed - expected) / (1 - expected) if expected < 1 else None


def summarize(rows):
    groups = defaultdict(list)
    for line, row in enumerate(rows, start=2):
        try:
            if set(row) != set(HEADER) or None in row.values():
                raise ValueError("invalid columns")
            variant, device, phase, status = (row[key].strip() for key in HEADER[:4])
            if not variant or not device or phase not in {"cold", "warm", "restored"}:
                raise ValueError("missing group or invalid phase")
            if status not in FAILURES | {"ok"}:
                raise ValueError("unrecognized status")
            record = {"status": status}
            if status == "ok":
                i, c, o = [int(row[k]) for k in HEADER[4:7]]
                first, decode, total = [float(row[k]) for k in HEADER[7:10]]
                if not 0 <= c <= i or o < 0:
                    raise ValueError("invalid token counts")
                if not all(math.isfinite(v) and 0 <= v <= total for v in (first, decode, total)):
                    raise ValueError("invalid times")
                human, judge = (row[k].strip() for k in HEADER[-2:])
                if bool(human) != bool(judge):
                    raise ValueError("ratings must be paired")
                record.update(inputs=i, cached=c, outputs=o, first=first, decode=decode,
                              total=total, pair=(human, judge) if human else None)
            groups[(variant, device, phase)].append(record)
        except (ValueError, TypeError) as exc:
            raise ValueError(f"Invalid data on line {line}. Check units, counts and paired labels.") from exc

    if not groups:
        raise ValueError("No measurements")
    results = []
    for key, trials in sorted(groups.items()):
        good = [t for t in trials if t["status"] == "ok"]
        timings = sorted(t["total"] for t in good)
        pairs = [t["pair"] for t in good if t["pair"]]
        inputs = sum(t["inputs"] for t in good)
        measured = [t for t in good if t["decode"] > 0]
        seconds = sum(t["decode"] for t in measured) / 1000
        results.append(dict(zip(HEADER[:3], key), trials=len(trials), completed=len(good),
                            status_counts=dict(Counter(t["status"] for t in trials)),
                            ttft_median_ms=median(t["first"] for t in good) if good else None,
                            total_median_ms=median(timings) if good else None,
                            total_p95_ms=timings[math.ceil(.95 * len(good)) - 1] if good else None,
                            cache_fraction=sum(t["cached"] for t in good) / inputs if inputs else None,
                            decode_rows=len(measured),
                            output_per_second=sum(t["outputs"] for t in measured) / seconds if seconds else None,
                            rating_pairs=len(pairs), kappa=kappa(pairs)))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=argparse.FileType("r", encoding="utf-8-sig"))
    args = parser.parse_args()
    with args.csv as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != HEADER:
            parser.error("Expected CSV header: " + ",".join(HEADER))
        try:
            print(json.dumps(summarize(reader), indent=2, allow_nan=False))
        except ValueError as exc:
            parser.error(str(exc))


if __name__ == "__main__":
    main()
