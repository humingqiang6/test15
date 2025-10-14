# 加载必要的库
if (!require(ggplot2)) {
  install.packages("ggplot2", repos = "https://cran.rstudio.com/")
  library(ggplot2)
}

# 创建示例数据
data <- data.frame(
  category = c("A", "B", "C", "D"),
  value = c(10, 15, 7, 12)
)

# 绘制柱状图
p <- ggplot(data, aes(x = category, y = value)) +
  geom_col(fill = "skyblue", alpha = 0.7) +
  labs(title = "示例柱状图", x = "类别", y = "值") +
  theme_minimal()

# 显示图形
print(p)

# 保存图形为PNG文件
ggsave("plot.png", plot = p, width = 8, height = 6, dpi = 300)

# 生成随机文件名并保存R代码
random_name <- paste0("plot_code_", sample(1000:9999, 1), ".r")
writeLines(as.character(match.call()), random_name)
cat("R代码已保存到:", random_name, "\n")