from pathlib import Path

module_dir = Path(__file__).resolve().parent
fp = module_dir / "freshwater_fish.txt"

with open(fp, "r", encoding="utf-8") as f:
    fish = sorted(set(f.readlines()))

with open(fp, "w", encoding="utf-8") as f:
    f.writelines(fish)
