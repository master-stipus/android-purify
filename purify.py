import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

# from pprint import pp

# User will have enter freshwater fish name to start deletion
# I was inspired by deleting repos from GitHub
module_dir = Path(__file__).resolve().parent
fish_file = module_dir / "freshwater_fish.txt"


def user_agree(key: str) -> bool:
    entered_key = input(
        f"Shall we begun? Write `{key}` if you agree else `q`: "
    ).strip()
    if entered_key == "q":
        sys.exit("Dying gracefully.")
    return key == entered_key


# Here I add only user-installed packages
packages = []

try:
    r = subprocess.run(
        ["adb", "shell", "pm", "list", "packages", "-3"],
        capture_output=True,
        text=True,
        check=True,
    )
except Exception as e:
    print("First-order disaster:", e)
else:
    packages = sorted(s.removeprefix("package:") for s in r.stdout.splitlines())

    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", suffix=".txt", delete=False
    ) as tmp:
        tmp.write("Mark packages you want to delete with `x`:\n\n")
        tmp.writelines(f"[]\t{p}\n" for p in packages)

        # Write data to disk immediately
        tmp.flush()
        os.fsync(tmp.fileno())

        tmp_path = tmp.name

    try:
        subprocess.run(["xed", tmp_path], capture_output=True)
        uninstallable_packages = []

        with open(tmp_path, "r", encoding="utf-8") as f:
            for s in f.readlines():
                if s.startswith("[x]"):
                    uninstallable_packages.append(s.split()[1].rstrip())

        if not uninstallable_packages:
            print("You have not selected any packages. Goodbye.")
        else:
            print("The following packages will be uninstalled:", end="\n\n")

            for i, p in enumerate(uninstallable_packages, start=1):
                print(f"{f'{i}.':<4} {p}")
            else:
                print()

            with fish_file.open("r", encoding="utf-8") as f:
                key = random.choice(f.readlines()).strip()

            while not user_agree(key):
                print("Weird shit. Let's try again")
            else:
                print()

            for p in uninstallable_packages:
                r = subprocess.run(
                    ["adb", "uninstall", p], capture_output=True, check=True
                )
                print(f"Uninstalled: {p}")

    except Exception as e:
        print(f"Second-order disaster: {e}")

    finally:
        Path(tmp_path).unlink(missing_ok=True)
        print(f"{tmp_path} has been deleted.")
