namespace py order_service

// Типы данных для заказа
struct Order {
  1: i64 id,
  2: string customer_name,
  3: string customer_email,
  4: list<OrderItem> items,
  5: double total_amount,
  6: string status, // e.g., "PENDING", "CONFIRMED", "SHIPPED", "DELIVERED"
  7: i64 created_at,
}

struct OrderItem {
  1: i64 product_id,
  2: string product_name,
  3: i32 quantity,
  4: double price,
}

// Исключение для ошибок
exception OrderNotFound {
  1: string message,
}

exception InvalidOrder {
  1: string message,
}

// Сервис
service OrderService {
  // Создать новый заказ
  Order create_order(1: Order order) throws (1: InvalidOrder error),

  // Получить заказ по ID
  Order get_order(1: i64 order_id) throws (1: OrderNotFound error),

  // Обновить статус заказа
  bool update_order_status(1: i64 order_id, 2: string new_status) throws (1: OrderNotFound error),

  // Удалить заказ
  bool delete_order(1: i64 order_id) throws (1: OrderNotFound error),
}