case class Point(x: Double, y: Double)

object PointExample extends App {
  val origin = Point(0.0, 0.0)
  val pointA = Point(3.5, 7.2)

  println(s"Origin: $origin")
  println(s"Point A: $pointA")
  println(s"Origin x: ${origin.x}, y: ${origin.y}")
}