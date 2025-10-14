// 定义一个表示坐标点的样例类
case class Point(x: Double, y: Double)

object PointExample extends App {
  // 创建一个 Point 实例
  val myPoint = Point(3.5, 7.2)
  println(s"创建的点是: $myPoint")

  // 样例类的其他特性演示
  println(s"点的 x 坐标: ${myPoint.x}")
  println(s"点的 y 坐标: ${myPoint.y}")

  // 使用 copy 方法创建一个修改后的副本
  val modifiedPoint = myPoint.copy(x = 10.0)
  println(s"修改 x 坐标后的点: $modifiedPoint")
}