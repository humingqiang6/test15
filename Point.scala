// 定义一个表示坐标点的样例类
case class Point(x: Double, y: Double)

object PointApp extends App {
  // 创建一个Point实例
  val myPoint = Point(3.5, 7.2)
  println(s"Created point: $myPoint")

  // 生成一个随机文件名
  val randomFileName = s"point_data_${scala.util.Random.nextInt(10000)}.txt"
  println(s"Saving to random file: $randomFileName")

  // 将点的信息写入随机命名的文件
  import java.io.{File, PrintWriter}
  val file = new File(randomFileName)
  val writer = new PrintWriter(file)
  try {
    writer.println(myPoint)
  } finally {
    writer.close()
  }

  println(s"Point data saved successfully to $randomFileName")
}