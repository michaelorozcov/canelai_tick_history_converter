import zipfile

from pathlib import Path
from typing import List


class ZipUtils:

    @staticmethod
    def unzip_file(src_file: Path, target_folder: Path) -> None:
        target_folder.mkdir(exist_ok=True)
        ZIP_READ_MODE: str = "r"
        zipfile.ZipFile(file=src_file, mode=ZIP_READ_MODE).extractall(target_folder)

    @staticmethod
    def unzip_files(src_files: List[Path], target_folder: Path) -> None:
        for file in src_files:
            ZipUtils.unzip_file(file, target_folder)
