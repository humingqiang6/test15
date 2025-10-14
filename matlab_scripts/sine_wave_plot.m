% This MATLAB script plots a sine wave.
% It generates a vector of x values from 0 to 2*pi,
% calculates the corresponding sine values,
% and plots the result with labels and a title.

% Define the range of x values
x = linspace(0, 2*pi, 1000);

% Calculate the sine values
y = sin(x);

% Create the plot
figure;
plot(x, y);

% Add labels and title
xlabel('x (radians)');
ylabel('sin(x)');
title('Plot of Sine Wave');
grid on;
