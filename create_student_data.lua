#!/usr/bin/env lua

-- 定义学生成绩表
local student_scores = {
    Alice = 92,
    Bob = 85,
    Charlie = 78,
    David = 96,
    Eve = 88
}

-- 计算平均分
local total_score = 0
local student_count = 0

for name, score in pairs(student_scores) do
    total_score = total_score + score
    student_count = student_count + 1
end

local average_score = total_score / student_count

-- 将结果打印到控制台以供确认
print("Student Scores:")
for name, score in pairs(student_scores) do
    print("  " .. name .. ": " .. score)
end
print("Average Score: " .. average_score)

-- 将表格和计算结果写入一个随机命名的.lua文件
local filename = "student_data_" .. os.time() .. math.random(1000, 9999) .. ".lua"
local file = io.open(filename, "w")

if file then
    file:write("-- 学生成绩数据和计算结果\n")
    file:write("return {\n")
    file:write("  scores = {\n")
    for name, score in pairs(student_scores) do
        file:write(string.format("    %s = %d,\n", name, score))
    end
    file:write("  },\n")
    file:write(string.format("  average = %.2f\n", average_score))
    file:write("}\n")
    file:close()
    print("\nData saved to: " .. filename)
else
    print("Error: Could not open file " .. filename .. " for writing.")
end
