// Testbench for D Flip-Flop
module dff_testbench;
  
  // Declare signals
  reg D, CLK, RST;
  wire Q, QN;
  
  // Instantiate the D flip-flop module (assuming module name is d_flip_flop)
  d_flip_flop uut (
    .D(D),
    .CLK(CLK),
    .RST(RST),
    .Q(Q),
    .QN(QN)
  );
  
  // Clock generation - 10 time units period
  initial begin
    CLK = 0;
    forever #5 CLK = ~CLK;  // Toggle clock every 5 time units
  end
  
  // Test sequence
  initial begin
    // Initialize signals
    D = 0;
    RST = 1;
    
    // Reset the flip-flop
    #10;
    RST = 0;
    
    // Test different input combinations
    #10;
    D = 1;
    #20;
    D = 0;
    #20;
    D = 1;
    #20;
    D = 0;
    #20;
    
    // Test reset
    RST = 1;
    #10;
    RST = 0;
    
    // Continue testing
    D = 1;
    #20;
    D = 0;
    #20;
    
    // End simulation
    $finish;
  end
  
  // Monitor outputs
  initial begin
    $monitor("Time=%0t, D=%b, CLK=%b, RST=%b, Q=%b, QN=%b", $time, D, CLK, RST, Q, QN);
  end

endmodule