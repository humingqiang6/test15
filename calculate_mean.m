function avg = calculate_mean(data)
% This function calculates the mean of the input array 'data'.
% Input:
%   data - a vector or matrix of numbers
% Output:
%   avg - the mean value of the elements in 'data'

    avg = mean(data(:)); % Calculate the mean, treating matrix inputs as a single column

end