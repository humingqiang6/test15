case class Point(x: Double, y: Double)

object PointApp extends App {
  val p1 = Point(1.0, 2.5)
  val p2 = Point(3.0, 4.0)
  println(s"Point 1: $p1")
  println(s"Point 2: $p2")
  println(s"Distance between p1 and p2: ${math.sqrt(math.pow(p2.x - p1.x, 2) + math.pow(p2.y - p1.y, 2))}")
}