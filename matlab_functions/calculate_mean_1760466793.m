function avg = calculate_mean(vec)
    if isempty(vec)
        avg = NaN;
    else
        avg = sum(vec) / length(vec);
    end
end
