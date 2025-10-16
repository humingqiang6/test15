// Testbench for Traffic Light Controller
module traffic_light_tb;

    reg clk;
    reg reset;
    wire [2:0] NS_light;  // North-South light: [2]Red, [1]Yellow, [0]Green
    wire [2:0] EW_light;  // East-West light: [2]Red, [1]Yellow, [0]Green

    // Instantiate the traffic light controller
    traffic_light_controller uut (
        .clk(clk),
        .reset(reset),
        .NS_light(NS_light),
        .EW_light(EW_light)
    );

    // Clock generation - 50 MHz clock (20ns period)
    initial begin
        clk = 0;
        forever #10 clk = ~clk;  // Toggle every 10 time units to get 20ns period
    end

    // Test sequence
    initial begin
        $display("Time, NS_light (R Y G), EW_light (R Y G)");
        $monitor("%0t ns, NS: %b, EW: %b", $time, NS_light, EW_light);
        
        // Initialize
        reset = 1;
        #50;
        reset = 0;
        #50;
        
        // Run simulation for a few cycles to see state transitions
        #200000000;  // Run for 200ms to see multiple state transitions
        
        $finish;
    end

endmodule