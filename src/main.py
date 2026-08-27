from typing import List
from pathlib import Path

from utils.ZipUtils import ZipUtils
from utils.MT5Utils import MT5Utils

zip_files_path: Path = Path(input("Enter zip files directory: "))

if not zip_files_path:
    raise

print("Reading: ", zip_files_path)

ZipUtils.unzip_files(zip_files_path, zip_files_path)
MT5Utils.convert_files_to_mt5(zip_files_path)
MT5Utils.merge_mt5_files(zip_files_path)
