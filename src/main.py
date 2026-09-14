from pathlib import Path
from app.Converter import Converter


def process_path(src: Path) -> None:

    absolute: Path = src.absolute()

    print("Reading: ", absolute)

    if absolute.exists():
        Converter.convert_zip_files(absolute)
    else:
        print("Not valid directory: ", absolute)


process_path(Path(input("Enter zip files directory: ")))
