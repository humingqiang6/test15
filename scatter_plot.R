# Скрипт R для создания диаграммы рассеяния и сохранения в файл со случайным именем

# Генерация случайных данных
set.seed(42) # Для воспроизводимости
x <- rnorm(100)
y <- 2 * x + rnorm(100, sd = 0.5)

# Создание имени файла
random_name <- paste0("scatter_plot_", sample(1000:9999, 1), ".png")

# Сохранение графика в файл
png(random_name, width = 800, height = 600)
plot(x, y, main = "Scatter Plot", xlab = "X", ylab = "Y", pch = 19, col = "blue")
abline(lm(y ~ x), col = "red") # Добавим линию регрессии
dev.off()

cat("График сохранен в файл:", random_name, "\n")