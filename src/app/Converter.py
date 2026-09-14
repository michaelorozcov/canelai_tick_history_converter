import csv
import shutil

from pathlib import Path
from itertools import islice
from typing import Any, List, IO

from utils.ZipUtils import ZipUtils

from utils.Constants import ZIP_FILE_PATTERN
from utils.Constants import MT5_HEADERS
from utils.Constants import CSV_READ_MODE, CSV_WRITE_MODE
from utils.Constants import CSV_ENCODING
from utils.Constants import CSV_NEW_LINE
from utils.Constants import CSV_FILE_PATTERN
from utils.Constants import MT5_FLAGS


class Converter:

    WORK_FOLDER: str = "mt5"
    UNZIP_FOLDER: str = "unzip"
    OUTPUT_FILE: str = "output.csv"
    OUTPUT_SEPARATOR: str = ","
    OUTPUT_CHUNK_SIZE: int = 10_000
    OUTPUT_MT5_FLAGS: str = str(MT5_FLAGS)

    @staticmethod
    def _clear_folder(folder: Path) -> None:
        for item in folder.iterdir():
            if item.is_file() or item.is_symlink():
                item.unlink()
            elif item.is_dir():
                shutil.rmtree(item)

    @staticmethod
    def _create_work_folder(src: Path) -> Path:
        work_folder: Path = src.joinpath(Converter.WORK_FOLDER)

        if work_folder.exists():
            Converter._clear_folder(work_folder)
        else:
            work_folder.mkdir(exist_ok=True)

        return work_folder

    @staticmethod
    def _create_unzip_folder(work_folder: Path) -> Path:
        unzip_folder: Path = work_folder.joinpath(Converter.UNZIP_FOLDER)
        unzip_folder.mkdir(exist_ok=True)
        return unzip_folder

    @staticmethod
    def _create_output_file(work_folder: Path) -> Path:
        return work_folder.joinpath(Converter.OUTPUT_FILE)

    @staticmethod
    def _unzip_files(zip_files: List[Path], target_folder: Path) -> None:
        ZipUtils.unzip_files(zip_files, target_folder)

    @staticmethod
    def _merge_file(csv_file: Path, output_file: IO[Any]) -> None:

        with csv_file.open(
            mode=CSV_READ_MODE,
            encoding=CSV_ENCODING,
            newline=CSV_NEW_LINE,
        ) as file:

            csv_reader = csv.reader(file, delimiter=Converter.OUTPUT_SEPARATOR)

            # Skip file header
            next(csv_reader)

            while chunk := list(islice(csv_reader, Converter.OUTPUT_CHUNK_SIZE)):
                output_file.writelines(
                    Converter.OUTPUT_SEPARATOR.join(
                        (
                            timestamp.removesuffix("Z"),
                            bid,
                            ask,
                            "0",
                            "0",
                            Converter.OUTPUT_MT5_FLAGS,
                        )
                    )
                    + "\n"
                    for _, _, timestamp, bid, ask in chunk
                )

    @staticmethod
    def _merge_files(src: Path, output: Path) -> None:

        files: List[Path] = sorted(src.glob(CSV_FILE_PATTERN))
        files_amount: int = len(files)
        print("Files amount: ", files_amount)

        with output.open(
            mode=CSV_WRITE_MODE,
            encoding=CSV_ENCODING,
            newline=CSV_NEW_LINE,
        ) as output_file:

            output_file.write(Converter.OUTPUT_SEPARATOR.join(MT5_HEADERS) + "\n")

            for index, file in enumerate(files, start=1):
                Converter._merge_file(file, output_file)

                progress = index / files_amount * 100
                print(f"Merged: {file.name}")
                print(f"Progress: {progress:.2f}%")

    @staticmethod
    def convert_zip_files(src: Path) -> None:

        zip_files: List[Path] = list(sorted(src.glob(ZIP_FILE_PATTERN)))
        if len(zip_files) == 0:
            raise Exception("Not zip files found in: ", src.absolute())

        work_folder: Path = Converter._create_work_folder(src)
        if not work_folder.exists():
            raise Exception("Error creating work folder: ", work_folder.absolute())

        unzip_folder: Path = Converter._create_unzip_folder(work_folder)
        Converter._unzip_files(zip_files, unzip_folder)

        output_file: Path = Converter._create_output_file(work_folder)
        Converter._merge_files(unzip_folder, output_file)
