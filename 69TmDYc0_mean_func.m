function avg = calculateMean(inputArray)
% This function calculates the mean of the input array
if isempty(inputArray)
    avg = NaN; % Return NaN for empty input
else
    avg = sum(inputArray(:)) / numel(inputArray);
end
end