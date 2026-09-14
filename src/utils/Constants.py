from typing import List

ZIP_FILE_PATTERN: str = "*.zip"
ZIP_READ_MODE: str = "r"

CSV_FILE_PATTERN: str = "*.csv"
CSV_READ_MODE: str = "r"
CSV_WRITE_MODE: str = "w"
CSV_ENCODING: str = "utf-8"
CSV_NEW_LINE: str = ""

TICK_FLAG_BID: int = 2  # Bid data/update
TICK_FLAG_ASK: int = 4  # Ask data/update
TICK_FLAG_LAST: int = 4  # Last data/update
TICK_FLAG_VOLUME: int = 4  # Volume data/update

MT5_FLAGS: int = TICK_FLAG_BID + TICK_FLAG_ASK
MT5_HEADERS: List[str] = ["Date", "Bid", "Ask", "Last", "Volume", "Flags"]
