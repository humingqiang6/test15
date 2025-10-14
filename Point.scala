// 定义一个表示坐标点的样例类
case class Point(x: Double, y: Double)

object PointMain extends App {
  // 创建一个 Point 实例
  val myPoint = Point(3.5, 7.2)
  println(s"创建的点是: $myPoint")
  // 将其字符串表示写入一个随机命名的文件
  import java.io.PrintWriter
  import java.util.UUID

  val fileName = s"point_data_${UUID.randomUUID().toString.substring(0, 8)}.txt"
  val writer = new PrintWriter(fileName)
  writer.write(myPoint.toString())
  writer.close()
  println(s"点的信息已写入文件: $fileName")
}
