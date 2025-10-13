# R script to create and save a bar plot

# Define data
categories <- c("A", "B", "C", "D")
values <- c(3, 1, 4, 2)

# Create the bar plot
barplot(values, 
        names.arg = categories,
        main = "Simple Bar Plot",
        xlab = "Categories",
        ylab = "Values",
        col = "skyblue",
        border = "black")

# Save the plot as a PNG file
png("barplot_output.png", width = 600, height = 400)
barplot(values, 
        names.arg = categories,
        main = "Simple Bar Plot",
        xlab = "Categories",
        ylab = "Values",
        col = "skyblue",
        border = "black")
dev.off() # Close the PNG device

cat("Bar plot saved as 'barplot_output.png'\n")