from __future__ import annotations

import csv
from pathlib import Path
from typing import Optional

INPUT_CSV = Path(__file__).with_name("in.csv")
OUTPUT_CSV = Path(__file__).with_name("out.csv")


class RatioCalculator:
    def __init__(self, input_file: Path, output_file: Path):
        self.input_file = input_file
        self.output_file = output_file
        self.fieldnames: list[str] = []
        self.rows: list[dict[str, str]] = []

    @staticmethod
    def safe_div(numerator: float, denominator: float) -> Optional[float]:
        """Divide safely, returning None when denominator is zero."""
        if denominator == 0 or denominator is None:
            return None
        return numerator / denominator

    def read_data(self) -> None:
        """Reads data from the input CSV file."""
        with self.input_file.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            self.rows = list(reader)
            self.fieldnames = list(reader.fieldnames or [])

    def calculate_ratios(self) -> list[dict[str, str]]:
        """Calculate PE and PB ratios for each row."""
        out: list[dict[str, str]] = []
        for row in self.rows:
            price = float(row.get("price", "") or 0)
            eps = float(row.get("eps", "") or 0)
            book_val = float(row.get("book_ratio", "") or 0)
            
            pe = self.safe_div(price, eps)
            pb = self.safe_div(price, book_val)
            
            out_row = dict(row)
            out_row["pe_ratio"] = f"{pe:.6g}" if pe is not None else ""
            out_row["pb_ratio"] = f"{pb:.6g}" if pb is not None else ""
            out.append(out_row)
            
        return out

    def write_data(self, out_rows: list[dict[str, str]]) -> None:
        """Writes the updated data to the output CSV file."""
        if not self.fieldnames:
            return

        # Append calculated columns while preserving original order.
        out_fieldnames = self.fieldnames.copy()
        if "pe_ratio" not in out_fieldnames:
            out_fieldnames.append("pe_ratio")
        if "pb_ratio" not in out_fieldnames:
            out_fieldnames.append("pb_ratio")

        with self.output_file.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=out_fieldnames)
            writer.writeheader()
            writer.writerows(out_rows)

    def process(self) -> None:
        """Main execution flow to read, process and write data."""
        self.read_data()
        if not self.rows:
            return
        out_rows = self.calculate_ratios()
        self.write_data(out_rows)


def main() -> None:
    calculator = RatioCalculator(INPUT_CSV, OUTPUT_CSV)
    calculator.process()


if __name__ == "__main__":
    main()
