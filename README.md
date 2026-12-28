# RV32IM Pipelined Processor · Group 04

**CO5020 Advanced Computer Architecture** · Department of Computer Engineering, University of Peradeniya

We are building a 32-bit, single-issue RISC-V processor in Verilog. The design overlaps five stages and targets 40 RV32I instructions and eight multiply/divide instructions from RV32M.

**Current status** — The lab plan, instruction encodings and datapath drawings are available. The program counter is the first working RTL unit. The remaining stages and full-processor tests are planned.

[![Five-stage pipeline showing data, control, forwarding and redirect paths](docs/diagrams/RV32IM-Pipeline.svg)](docs/diagrams/RV32IM-Pipeline.svg)

## Run the checks

With Python 3.8+ and Icarus Verilog (`iverilog` and `vvp`) on your PATH, run this from the repository root.

```sh
python scripts/check.py
```

The script checks for overlapping instruction encodings, decodes the nine-word trace and simulates the program counter. See the [developer guide](DEV_GUIDE.md) for waveform viewing and adding tests.

## Design and verification

| Milestone | Material |
| --- | --- |
| 1. Plan the architecture | [Lab plan and tests T01–T27](docs/RV32IM-Lab-Plan.pdf) · [Instruction matrix](docs/instruction_support_matrix.md) · [Decode CSV](docs/RV32IM-Decode.csv) |
| 2. Build hardware units | [Verilog sources](src/rtl/) · [Unit tests](tb/unit/) |
| 3. Connect the pipeline and memories | [Editable datapath](docs/diagrams/RV32IM-Pipeline.drawio) · [Hardware paths](docs/diagrams/RV32IM-Hardware-Paths.drawio) · [Instruction paths](docs/diagrams/RV32IM-Instruction-Paths.drawio) |
| 4. Verify hazards and control flow | [Assembly trace](programs/RV32IM-Trace.S) · [ROM image](programs/RV32IM-Trace.hex) · [T20 expected results](tb/integration/README.md) |

## Pipeline design

| Stage | Work |
| --- | --- |
| IF · Fetch | Start at byte address zero. Fetch a 32-bit word and compute PC + 4. |
| ID · Decode | Read two registers, generate the immediate and identify which source fields the instruction uses. |
| EX · Execute | Forward operands, compute arithmetic results and addresses, resolve branches and jumps, and detect faults. |
| MEM · Memory | Access separate little-endian data RAM with byte enables and load extension. |
| WB · Writeback | Select the execution result, loaded value or link address. Keep x0 at zero. |

The first simulation assumes single-cycle memory reads and a combinational multiply/divide unit. A dependent instruction stalls for one cycle after a load. A taken branch or jump discards both younger instructions. A fault stops fetch and allows older instructions to finish.

[Project page source](docs/README.md) · [Group 04 repository](https://github.com/cepdnaclk/e23-co5020-RV32IM-Pipelined-Processor-Group-04)
