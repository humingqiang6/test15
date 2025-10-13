# 生成示例数据
categories <- c("A", "B", "C", "D", "E")
values <- c(23, 45, 56, 78, 32)

# 设置PNG图形设备，文件名是固定的，但脚本文件名是随机的
png("barplot.png", width = 800, height = 600)

# 创建柱状图
barplot(values,
        names.arg = categories,
        main = "示例柱状图",
        xlab = "类别",
        ylab = "值",
        col = "skyblue",
        border = "black")

# 关闭图形设备，保存文件
dev.off()