import os
import sys
from pathlib import Path

LINE = "Your grandmother says I'm not allowed to joke about her driving in the family group chat. I'm not joking. The mailbox knows what it did."


def main() -> None:
    if len(sys.argv) > 1:
        output_path = Path(sys.argv[1])
    else:
        os.makedirs("/output", exist_ok=True)
        output_path = Path("/output/entry.txt")

    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
