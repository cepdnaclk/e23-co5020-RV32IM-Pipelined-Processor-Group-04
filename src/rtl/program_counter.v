`timescale 1ns/1ps

// IF stage. Control must enable the PC on a redirect and hold it on a fault.
module program_counter (
    input  wire        clk,
    input  wire        reset,
    input  wire        pc_en,
    input  wire        redirect,
    input  wire [31:0] target,
    output reg  [31:0] pc,
    output wire [31:0] pc4
);
    assign pc4 = pc + 32'd4;

    always @(posedge clk) begin
        if (reset)
            pc <= 32'd0;
        else if (pc_en)
            pc <= redirect ? target : pc4;
    end
endmodule
