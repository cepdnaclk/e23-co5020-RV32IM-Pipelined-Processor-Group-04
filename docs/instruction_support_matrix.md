# RV32IM instruction matrix

The [decode table](RV32IM-Decode.csv) defines 48 planned encodings. A row matches when `(insn & mask) == match`. The table describes the design target. Execution coverage will come from RTL tests.

| Family | Format | Instructions | Sources | Result |
| --- | --- | --- | --- | --- |
| Register ALU | R | ADD, SUB, SLL, SLT, SLTU, XOR, SRL, SRA, OR, AND | rs1, rs2 | ALU |
| Immediate ALU | I | ADDI, SLTI, SLTIU, XORI, ORI, ANDI, SLLI, SRLI, SRAI | rs1 | ALU |
| Loads | I | LB, LH, LW, LBU, LHU | rs1 | Extended data |
| Stores | S | SB, SH, SW | rs1, rs2 | RAM write |
| Branches | B | BEQ, BNE, BLT, BGE, BLTU, BGEU | rs1, rs2 | Conditional redirect |
| Upper immediate | U | LUI, AUIPC | None | Immediate or PC + immediate |
| Direct jump | J | JAL | None | Redirect and PC + 4 |
| Indirect jump | I | JALR | rs1 | Redirect and PC + 4 |
| Ordering | I | FENCE | None | In-order memory access |
| Environment | I | ECALL, EBREAK | None | Trap |
| Multiply | R | MUL, MULH, MULHSU, MULHU | rs1, rs2 | Low or high product |
| Divide | R | DIV, DIVU, REM, REMU | rs1, rs2 | Quotient or remainder |

## Control rules

- Use source flags to exclude immediate bits from register comparisons. For stores, forward rs2 before selecting the immediate for address generation.
- Clear bit 0 of a JALR target before checking four-byte alignment. Check branch target alignment only when the branch is taken.
- FENCE needs no additional wait in the initial memory model because memory operations complete in order without buffering.
- For an invalid encoding, disable memory and register writes and signal an illegal instruction. A bubble has a cleared valid bit and cannot raise a trap.
- Report faults through `trap_valid`, `trap_pc` and `trap_cause`. ECALL uses cause 11 and EBREAK uses 3 in the lab environment. Privileged handlers, CSRs and FENCE.I are outside this baseline.

See pages 2–5 of the [lab plan](RV32IM-Lab-Plan.pdf) for function fields, controls and pipeline register contents.
