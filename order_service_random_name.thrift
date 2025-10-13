namespace py orderservice
namespace java orderservice

// Определение типа для элемента заказа
struct OrderItem {
    1: i32 productId,
    2: string name,
    3: i32 quantity,
    4: double price
}

// Определение типа для адреса
struct Address {
    1: string street,
    2: string city,
    3: string state,
    4: string zipCode
}

// Определение основного типа заказа
struct Order {
    1: i64 id,
    2: list<OrderItem> items,
    3: Address shippingAddress,
    4: double totalAmount,
    5: string status // e.g., "PENDING", "SHIPPED", "DELIVERED"
}

// Исключение для ошибок
exception OrderNotFoundException {
    1: string message
}

exception InvalidOrderException {
    1: string message
}

// Определение сервиса
service OrderService {
    // Создать новый заказ
    Order createOrder(1: Order order) throws (1: InvalidOrderException e),

    // Получить заказ по ID
    Order getOrder(1: i64 orderId) throws (1: OrderNotFoundException e),

    // Обновить статус заказа
    void updateOrderStatus(1: i64 orderId, 2: string newStatus) throws (1: OrderNotFoundException e),

    // Получить все заказы пользователя (упрощённый пример с фиктивным ID)
    list<Order> getOrdersForUser(1: i64 userId)
}