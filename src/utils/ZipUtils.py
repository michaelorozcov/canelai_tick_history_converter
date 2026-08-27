import zipfile

from pathlib import Path


class ZipUtils:

    @staticmethod
    def unzip_files(src_path: Path, target_path: Path) -> None:

        target_path.mkdir(exist_ok=True)
        read_mode: str = "r"

        for zip_file in sorted(src_path.glob("*.zip")):
            print("Unzip: ", zip_file.name)
            with zipfile.ZipFile(zip_file, read_mode) as zip_ref:
                zip_ref.extractall(target_path)
