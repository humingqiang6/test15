defmodule GreetingModule do
  @doc """
  Функция приветствия. Выводит сообщение в стандартный вывод.
  """
  def greet(name) do
    IO.puts("Hello, #{name}!")
  end
end