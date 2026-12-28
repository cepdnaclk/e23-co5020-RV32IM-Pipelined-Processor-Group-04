# Lab plan T20. Set the data word at byte address 0 to 6 before reset.
    .option norvc
    .text
    .globl _start
_start:
    lw   x1, 0(x0)
    add  x2, x1, x1
    mul  x3, x2, x1
    sw   x3, 4(x0)
    beq  x3, x3, target
    sw   x0, 4(x0)      # Squash
    addi x4, x0, 1      # Squash
target:
    addi x4, x3, -1
    ebreak
