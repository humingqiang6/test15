defmodule Greeter do
  @moduledoc """
  Модуль для приветствий.
  """

  @doc """
  Возвращает приветствие для указанного имени.
  """
  def hello(name) do
    "Hello, #{name}!"
  end
end