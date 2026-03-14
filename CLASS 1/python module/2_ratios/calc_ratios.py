from __future__ import annotations

import csv

from pathlib import Path

from typing import Iterable, Mapping, Optional

INPUT_CSV = Path(__file__).with_name("in.csv")

OUTPUT_CSV = Path(__file__).with_name("out.csv")

 

def safe_div(numerator: float, denominator: float) -> Optional[float]:

    """Divide safely, returning None when denominator is zero."""

    if denominator == 0 or denominator is None:

        return None

    return numerator / denominator

 

def calculate_ratios(rows: list[dict[str, str]]) -> list[dict[str, str]]:

    """Calculate PE and PB ratios for each row."""

    out: list[dict[str, str]] = []

    for row in rows:

        price = float(row.get("price", "") or 0)

        eps = float(row.get("eps", "") or 0)

        book_val = float(row.get("book_ratio", "") or 0)

        pe = safe_div(price, eps)

        pb = safe_div(price, book_val)

        out_row = dict(row)

        out_row["pe_ratio"] = f"{pe:.6g}" if pe is not None else ""

        out_row["pb_ratio"] = f"{pb:.6g}" if pb is not None else ""

        out.append(out_row)

    return out

 

def main() -> None:

    with INPUT_CSV.open(newline="", encoding="utf-8") as f:

        reader = csv.DictReader(f)

        rows = list(reader)

        if not rows:

            return

        fieldnames = list(reader.fieldnames or [])

        # Append calculated columns while preserving original order.

        fieldnames += ["pe_ratio", "pb_ratio"]

    out_rows = calculate_ratios(rows)

    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(out_rows)

 

if __name__ == "__main__":

    main()