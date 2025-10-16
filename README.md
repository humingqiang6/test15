# Elixir 编译时信息宏

这个项目定义了一个Elixir宏，用于在编译时收集和保存编译信息。

## 功能

- 定义了一个名为 `print_and_save_compile_info/1` 的宏
- 在编译时收集以下信息：
  - 模块名称
  - 源文件路径
  - 行号
  - 时间戳
  - 节点信息
  - Elixir版本
  - OTP版本
- 将收集到的信息保存到随机命名的.ex文件中
- 在编译时打印收集到的信息

## 使用方法

```elixir
defmodule YourModule do
  require CompileInfoMacro
  CompileInfoMacro.print_and_save_compile_info(__MODULE__)
  
  # 你的模块代码
end
```

## 实现细节

宏使用 `__CALLER__` 来获取调用上下文信息，并使用 `System.system_time/1` 和 `:rand.uniform/1` 来生成随机文件名。编译时信息以Elixir术语格式保存到文件中。

## 示例

运行 `example_usage.ex` 文件会创建两个随机命名的文件，每个文件包含对应模块的编译时信息。