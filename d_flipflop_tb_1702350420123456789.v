// Тестовая плата для D-триггера
`timescale 1ns / 1ps

module d_flipflop_tb;
    // Объявление сигналов
    reg clk;
    reg reset;
    reg d;
    wire q;
    wire q_not;

    // Инстанс D-триггера (предполагается, что модуль называется d_flipflop)
    d_flipflop uut (
        .clk(clk),
        .reset(reset),
        .d(d),
        .q(q),
        .q_not(q_not)
    );

    // Генерация тактового сигнала
    initial begin
        clk = 0;
        forever #5 clk = ~clk; // Тактовый сигнал с периодом 10
    end

    // Основной тест
    initial begin
        // Инициализация сигналов
        reset = 1;
        d = 0;
        #10;
        
        // Сброс
        reset = 0;
        #10;
        
        // Тестирование различных значений на входе D
        d = 1;
        #20;
        
        d = 0;
        #20;
        
        d = 1;
        #20;
        
        d = 0;
        #20;
        
        // Завершение симуляции
        $finish;
    end

    // Отслеживание сигналов
    initial begin
        $monitor("Time: %0t | CLK: %b | RESET: %b | D: %b | Q: %b | Q_NOT: %b", 
                 $time, clk, reset, d, q, q_not);
    end
endmodule