# Traffic Light Controller

This project implements a traffic light controller using a finite state machine in Verilog.

## Design Overview

The traffic light controller manages two sets of lights:
- North-South (NS) lights: Red, Yellow, Green
- East-West (EW) lights: Red, Yellow, Green

## States

The FSM has the following states:
- `IDLE`: Both directions show red lights (safety state)
- `NS_GREEN`: North-South shows green, East-West shows red
- `NS_YELLOW`: North-South shows yellow, East-West shows red
- `EW_GREEN`: North-South shows red, East-West shows green
- `EW_YELLOW`: North-South shows red, East-West shows yellow

## Timing

- NS Green: 5 seconds (simulated with 5,000,000 clock cycles)
- NS Yellow: 1 second (simulated with 1,000,000 clock cycles)
- EW Green: 5 seconds (simulated with 5,000,000 clock cycles)
- EW Yellow: 1 second (simulated with 1,000,000 clock cycles)

## Light Encoding

Each light set is encoded as a 3-bit vector `[R, Y, G]`:
- Bit 2 (MSB): Red light
- Bit 1: Yellow light
- Bit 0 (LSB): Green light
- `1` = light ON, `0` = light OFF

## Files

- `traffic_light_controller.v`: Main FSM implementation
- `traffic_light_tb.v`: Testbench for simulation
- `README.md`: This documentation

## Simulation Results

The simulation shows the correct state transitions:
- Start in IDLE (both red): NS: 100, EW: 100
- Transition to NS_GREEN: NS: 001 (green), EW: 100 (red)
- After timer, NS_YELLOW: NS: 010 (yellow), EW: 100 (red)
- Then EW_GREEN: NS: 100 (red), EW: 001 (green)

The controller cycles through these states continuously, ensuring safe traffic flow in both directions.