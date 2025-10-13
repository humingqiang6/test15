# R script to create a bar chart and save it

# Define data
categories <- c("A", "B", "C", "D")
values <- c(10, 25, 15, 30)

# Create the bar chart
barplot(values, 
        names.arg = categories,
        main = "Simple Bar Chart",
        xlab = "Categories",
        ylab = "Values",
        col = "skyblue",
        border = "black")

# Optionally, save the plot to a file
# png("barchart.png") # or pdf, jpeg, etc.
# barplot(values, names.arg = categories, main = "Simple Bar Chart", xlab = "Categories", ylab = "Values", col = "skyblue", border = "black")
# dev.off()