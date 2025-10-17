# Zig Point Structure Example

This directory contains an example of a Zig structure for storing point information and a sample output file.

## Files

- `point.zig`: Contains the Zig code that defines a Point structure and saves point data to a file with a random name.
- `jlKeHolnpmeWnvt4.txt`: An example output file containing point data (manually created since Zig is not installed in the environment).

## Point Structure in Zig

The `Point` structure in Zig is defined as:

```zig
const Point = struct {
    x: f32,
    y: f32,
};
```

This structure stores two floating-point values representing the coordinates of a point.

## How to Use

If Zig is installed on your system, you can:

1. Save the code in `point.zig` to a file
2. Compile it with: `zig build-exe point.zig`
3. Run the executable: `./point`

This will create a new file with random name containing the point data.