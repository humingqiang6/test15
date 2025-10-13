namespace py order_service

struct Order {
  1: i64 id,
  2: string customer_name,
  3: string product,
  4: i32 quantity,
  5: double price,
  6: string status = "PENDING"
}

exception InvalidOperation {
  1: i32 code,
  2: string reason
}

service OrderProcessor {
  Order createOrder(1: string customer_name, 2: string product, 3: i32 quantity, 4: double price) throws (1: InvalidOperation ouch),
  Order getOrder(1: i64 id) throws (1: InvalidOperation ouch),
  bool updateOrderStatus(1: i64 id, 2: string status) throws (1: InvalidOperation ouch),
  list<Order> listOrders() throws (1: InvalidOperation ouch)
}