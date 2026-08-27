import csv

from csv import DictReader
from csv import DictWriter
from pathlib import Path

from utils.Constants import CSV_READ_MODE
from utils.Constants import CSV_WRITE_MODE
from utils.Constants import CSV_ENCODING
from utils.Constants import CSV_NEW_LINE
from utils.Constants import MT5_HEADERS
from utils.Constants import MT5_FLAGS


class MT5Utils:

    @staticmethod
    def convert_files_to_mt5(csv_files: Path) -> None:

        csv_file_pattern: str = "*.csv"
        for csv_file in sorted(csv_files.glob(csv_file_pattern)):
            MT5Utils._convert_file_to_mt5(csv_file)

    @staticmethod
    def _convert_file_to_mt5(csv_file: Path) -> None:

        mt5_file: Path = csv_file.with_name(f"MT5_{csv_file.name}")
        print("CSV to MT5: ", csv_file.name, " -> ", mt5_file.name)

        csv_reader: DictReader = csv.DictReader(
            csv_file.open(CSV_READ_MODE, encoding=CSV_ENCODING, newline=CSV_NEW_LINE)
        )

        csv_writer: DictWriter = csv.DictWriter(
            mt5_file.open(CSV_WRITE_MODE, encoding=CSV_ENCODING, newline=CSV_NEW_LINE),
            fieldnames=MT5_HEADERS,
        )

        csv_writer.writeheader()

        for row in csv_reader:
            csv_writer.writerow(
                {
                    "Date": row["Timestamp"].removesuffix("Z"),
                    "Bid": row["Bid"],
                    "Ask": row["Ask"],
                    "Last": "0",
                    "Volume": "0",
                    "Flags": MT5_FLAGS,
                }
            )

    @staticmethod
    def merge_mt5_files(mt5_files: Path, mt5_prefix: str = "MT5_") -> None:

        mt5_merged_file: Path = mt5_files.joinpath("Merged_MT5.csv")
        mt5_file_pattern: str = mt5_prefix + "*.csv"

        print("Merge into: ", mt5_merged_file.name)

        csv_writer = csv.writer(
            mt5_merged_file.open(
                CSV_WRITE_MODE, encoding=CSV_ENCODING, newline=CSV_NEW_LINE
            )
        )

        csv_writer.writerow(MT5_HEADERS)

        for mt5_file in sorted(mt5_files.glob(mt5_file_pattern)):

            print("Merging: ", mt5_file.name)

            csv_reader = csv.reader(
                mt5_file.open(
                    CSV_READ_MODE, encoding=CSV_ENCODING, newline=CSV_NEW_LINE
                )
            )

            # Skip CSV header
            next(csv_reader)

            for csv_row in csv_reader:
                csv_writer.writerow(csv_row)
