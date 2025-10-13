`timescale 1ns / 1ps

module tb_dff();
    reg clk;
    reg rst_n;
    reg d;
    wire q;

    // Instantiate the D Flip-Flop module (assuming it's called 'dff')
    // The module 'dff' should have the following ports:
    // input clk, rst_n, d
    // output q
    dff uut (
        .clk(clk),
        .rst_n(rst_n),
        .d(d),
        .q(q)
    );

    // Generate clock signal (10ns period)
    initial begin
        clk = 0;
        forever #5 clk = ~clk;
    end

    // Main test sequence
    initial begin
        // Initialize signals
        d = 0;
        rst_n = 0; // Assert reset

        // Wait for a few clock cycles
        #20;

        // Deassert reset
        rst_n = 1;
        #10;

        // Apply test vectors
        d = 1; #20;
        d = 0; #20;
        d = 1; #20;
        d = 0; #20;

        // Finish simulation
        #20 $finish;
    end

    // Monitor output
    initial begin
        $monitor("Time: %0t ns, CLK: %b, RST_N: %b, D: %b, Q: %b", $time, clk, rst_n, d, q);
    end
endmodule