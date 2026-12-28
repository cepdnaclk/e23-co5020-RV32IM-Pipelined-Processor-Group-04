---
layout: home
permalink: index.html
repository-name: e23-co5020-RV32IM-Pipelined-Processor-Group-04
title: RV32IM Pipelined Processor
---

# RV32IM Pipelined Processor

**Group 04 · CO5020 Advanced Computer Architecture**

Department of Computer Engineering, University of Peradeniya

We are designing a five-stage RISC-V processor that can fetch a new instruction while older instructions execute, access memory and write their results. Our first milestone is to verify each hardware unit in Verilog. The program counter is ready for simulation.

[![Overview of the five pipeline stages and feedback paths](images/RV32IM-Hardware-Overview.png)](images/RV32IM-Hardware-Overview.png)

## Following a load through the pipeline

Consider the first two instructions of our test program.

```asm
lw  x1, 0(x0)
add x2, x1, x1
```

The load reads 6 from data memory. The next instruction needs that value on both inputs. The processor must hold fetch and decode for one cycle, then forward the loaded value to the adder. The expected result in x2 is 12.

[![Load path from instruction fetch to register writeback](images/RV32IM-Hardware-Load.png)](images/RV32IM-Hardware-Load.png)

The rest of the program multiplies 12 by 6, stores 72 and takes a branch over a second store. Checking that only one store commits tells us whether the pipeline discarded the wrong-path instruction.

## Design files

- [Lab plan, cycle trace and 27 proposed tests](RV32IM-Lab-Plan.pdf)
- [Five-stage datapath and control signals](diagrams/RV32IM-Pipeline.svg)
- [Instruction encodings for RV32I and RV32M](RV32IM-Decode.csv)
- [Source code and project status](https://github.com/cepdnaclk/e23-co5020-RV32IM-Pipelined-Processor-Group-04)
- [Simulation guide](https://github.com/cepdnaclk/e23-co5020-RV32IM-Pipelined-Processor-Group-04/blob/main/DEV_GUIDE.md)

[Department of Computer Engineering](https://www.ce.pdn.ac.lk/) · [University of Peradeniya](https://www.pdn.ac.lk/)
