function avg = compute_average(vec)
    % Вычисляет среднее значение вектора или массива
    % Вход: vec - вектор или массив чисел
    % Выход: avg - среднее значение элементов vec

    avg = sum(vec) / numel(vec);
end