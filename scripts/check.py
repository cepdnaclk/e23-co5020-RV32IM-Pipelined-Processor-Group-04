"""Check the planning files and run the Group 04 RTL unit tests."""

import csv
from itertools import combinations
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def check_plan():
    patterns = {}
    with (ROOT / "docs/RV32IM-Decode.csv").open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name = row["mnemonic"]
            mask, match = int(row["mask"], 16), int(row["match"], 16)
            if name in patterns or not 0 <= mask <= 0xFFFFFFFF or match & ~mask:
                raise ValueError(f"Duplicate mnemonic or invalid mask/match for {name}")
            if mask & 0x7F != 0x7F or match & 0x7F != int(row["opcode_hex"], 16):
                raise ValueError(f"Opcode mismatch for {name}")
            patterns[name] = (mask, match)

    if len(patterns) != 48:
        raise ValueError(f"Expected 48 instructions, found {len(patterns)}")
    for (a, (ma, va)), (b, (mb, vb)) in combinations(patterns.items(), 2):
        # Patterns overlap if every bit fixed by both patterns agrees.
        if ((va ^ vb) & ma & mb) == 0:
            raise ValueError(f"Overlapping decode patterns for {a} and {b}")

    def decode(word):
        return next((name for name, (mask, match) in patterns.items()
                     if word & mask == match), None)

    if decode(0x02001013) is not None:
        raise ValueError("T04 illegal shift encoding matched a decode row")
    print("PASS 48 distinct, non-overlapping patterns and T04 illegal shift check")

    words = (ROOT / "programs/RV32IM-Trace.hex").read_text().splitlines()
    expected = "LW ADD MUL SW BEQ SW ADDI ADDI EBREAK".split()
    if len(words) != len(expected):
        raise ValueError("Expected nine instruction words in the T20 trace")
    for index, (word, name) in enumerate(zip(words, expected)):
        if len(word) != 8 or decode(int(word, 16)) != name:
            raise ValueError(f"T20 PC {4 * index:#04x}: expected {name}, got {word}")
    print("PASS T20 instruction sequence (decode only)")


def simulate(name, sources):
    top = name + "_tb"
    output = f"build/{name}.vvp"
    subprocess.run(["iverilog", "-g2005", "-Wall", "-s", top, "-o", output,
                    *sources, f"tb/unit/{top}.v"], cwd=ROOT, check=True)
    subprocess.run(["vvp", output], cwd=ROOT, check=True)


if __name__ == "__main__":
    try:
        check_plan()
        (ROOT / "build").mkdir(exist_ok=True)
        simulate("program_counter", ["src/rtl/program_counter.v"])
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"FAIL {error}")
