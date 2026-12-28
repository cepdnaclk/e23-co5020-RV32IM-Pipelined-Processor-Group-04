# Pipeline tests

Start with **T20** on page 6 of the [lab plan](../../docs/RV32IM-Lab-Plan.pdf)
once the stages are connected. The trace below is the expected behavior.

1. Fill unused instruction words with `00000013` (NOP). Load
   [the nine words](../../programs/RV32IM-Trace.hex) at ROM indices 0–8.
   Index the ROM with `pc >> 2`. Set the data word at byte address 0 to 6.
2. Count the first fetch of PC 0 as cycle 1. Expect a single load-use stall
   in cycle 3. In cycle 8 the store writes 72 to byte address 4 and the
   taken branch squashes the instructions at `0x14` and `0x18`.
3. Expect an EBREAK trap in EX at cycle 12 with `trap_pc = 0x20` and
   `trap_cause = 3`. Allow the older ADDI to write back at the end of cycle 13.

Check that exactly one store committed, the word at byte address 4 is 72,
and x1 through x4 contain 6, 12, 72 and 71 respectively. Count writes as
well as checking final values so a later write cannot hide a wrong-path update.
