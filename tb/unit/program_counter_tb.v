`timescale 1ns/1ps

module program_counter_tb;
    reg clk = 0;
    reg reset, pc_en, redirect;
    reg [31:0] target;
    wire [31:0] pc, pc4;

    program_counter dut (
        .clk(clk), .reset(reset), .pc_en(pc_en), .redirect(redirect),
        .target(target), .pc(pc), .pc4(pc4)
    );

    always #5 clk = ~clk;

    task step;
        input [31:0] expected;
        begin
            @(posedge clk);
            #1; // Sample after the nonblocking register update.
            if (pc !== expected || pc4 !== expected + 32'd4) begin
                $display("FAIL at %0t: pc=%h pc4=%h expected pc=%h", $time, pc, pc4, expected);
                $finish_and_return(1);
            end
        end
    endtask

    initial begin
        $dumpfile("build/program_counter.vcd");
        $dumpvars(0, program_counter_tb);

        // Lab plan T01, byte addresses 0, 4, 8, 8, 0x40.
        reset = 1;
        pc_en = 0;
        redirect = 0;
        target = 32'h40;
        step(0);
        reset = 0;
        pc_en = 1;
        step(4);
        step(8);
        pc_en = 0;
        step(8);
        pc_en = 1;
        redirect = 1;
        step(32'h40);

        // Wrap around the 32-bit address space, then reset during a redirect.
        target = 32'hffff_fffc;
        step(32'hffff_fffc);
        redirect = 0;
        step(0);
        step(4);
        reset = 1;
        redirect = 1;
        step(0);

        $display("PASS program_counter (T01, wraparound, reset priority)");
        $finish;
    end
endmodule
