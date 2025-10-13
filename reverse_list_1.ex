defmodule ReverseList do
  def reverse(list) do
    list
    |> Enum.reverse()
  end
end

# Example usage:
IO.inspect(ReverseList.reverse([1, 2, 3, 4, 5]))