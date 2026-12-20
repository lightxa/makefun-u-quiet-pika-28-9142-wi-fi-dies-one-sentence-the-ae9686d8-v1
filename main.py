# Wi-Fi Dies, One Sentence: The Funny Backup Plan
# Candidates considered:
#   - When the Wi-Fi dies, I will read a book and stare at the wall in turns.
#   - When the Wi-Fi dies, I will teach my houseplants the names of every cable I own.
#   - When the Wi-Fi dies, I will hold a support group for my devices by candlelight.
# Why the winner won: The winner is one clean sentence with a specific surprising ritual, and the confessing printer plus router fireplace gives it a repeatable image.
# Revision: adding the printer confession and the router fireplace turned a mild support group gag into a scene with a second laugh at the end.
import os
from pathlib import Path

ENTRY = 'When the Wi-Fi dies, I will hold a candlelit support group for my devices, where the printer confesses first and we all pretend the blinking router is a fireplace.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
