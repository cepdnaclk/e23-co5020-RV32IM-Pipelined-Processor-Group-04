# Development and simulation

Run commands from the repository root. Install Python 3.8 or later and Icarus Verilog. GTKWave is optional. The check script uses only the Python standard library.

```sh
python scripts/check.py
```

A successful run prints a pass message for the decode patterns, the trace instruction sequence and the program counter. A failed check or simulation returns a nonzero exit code. The script creates `build/` for generated files.

## Inspect the program counter

```sh
gtkwave build/program_counter.vcd
```

Add `clk`, `reset`, `pc_en`, `redirect`, `target`, `pc` and `pc4`. Display addresses in hexadecimal. The first five rising edges should give the following results.

| Edge | Input | PC | PC + 4 |
| --- | --- | --- | --- |
| 1 | Reset | 0x00 | 0x04 |
| 2 | Advance | 0x04 | 0x08 |
| 3 | Advance | 0x08 | 0x0C |
| 4 | Hold | 0x08 | 0x0C |
| 5 | Redirect | 0x40 | 0x44 |

Reset is synchronous and active high. The PC only samples a redirect when `pc_en` is high. The pipeline controller must enable the PC for a taken redirect and hold it on a fault.

To rerun just this test after creating `build/`, use these commands.

```sh
iverilog -g2005 -Wall -s program_counter_tb -o build/program_counter.vvp src/rtl/program_counter.v tb/unit/program_counter_tb.v
vvp build/program_counter.vvp
```

## Add a hardware unit

1. Pick the relevant test IDs on pages 7–8 of the [lab plan](docs/RV32IM-Lab-Plan.pdf). Check the signal widths on page 5 before wiring interfaces.
2. Put synthesizable Verilog-2005 in `src/rtl/<unit>.v`. Keep delays and waveform dumps in the testbench.
3. Add `tb/unit/<unit>_tb.v` with a matching top module. Compare outputs with `!==` to catch unknown values. Use Icarus's `$finish_and_return(1)` on failure. See the [PC test](tb/unit/program_counter_tb.v).
4. Add a `simulate` call in [scripts/check.py](scripts/check.py) listing the unit and its dependencies. Run the checks and keep generated files under `build/`.
5. For tests spanning several stages, use [tb/integration](tb/integration/). The first planned program exercises a load-use stall, forwarding, branch squashing and trap handling.

## Edit the project page

The [department template](https://projects.ce.pdn.ac.lk/docs/how-to-add-a-project/) uses [docs/README.md](docs/README.md) for the project page. Keep the team and supervisor records in [docs/data/index.json](docs/data/index.json) up to date. Open the files under [docs/diagrams](docs/diagrams/) in diagrams.net and re-export the SVG when changing the main pipeline drawing.
