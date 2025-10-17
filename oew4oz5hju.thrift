namespace java com.example.orderservice
namespace py order_service
namespace cpp order_service

// Order status enumeration
enum OrderStatus {
    PENDING = 1,
    CONFIRMED = 2,
    PROCESSING = 3,
    SHIPPED = 4,
    DELIVERED = 5,
    CANCELLED = 6
}

// Order item structure
struct OrderItem {
    1: i32 product_id,
    2: string product_name,
    3: i32 quantity,
    4: double price
}

// Order structure
struct Order {
    1: i64 order_id,
    2: string customer_name,
    3: string customer_email,
    4: list<OrderItem> items,
    5: double total_amount,
    6: OrderStatus status,
    7: i64 created_at,
    8: i64 updated_at
}

// Request for creating an order
struct CreateOrderRequest {
    1: string customer_name,
    2: string customer_email,
    3: list<OrderItem> items
}

// Response for creating an order
struct CreateOrderResponse {
    1: bool success,
    2: string message,
    3: i64 order_id,
    4: OrderStatus status
}

// Request for getting an order
struct GetOrderRequest {
    1: i64 order_id
}

// Request for updating an order status
struct UpdateOrderStatusRequest {
    1: i64 order_id,
    2: OrderStatus status
}

// Response for updating an order status
struct UpdateOrderStatusResponse {
    1: bool success,
    2: string message
}

// Exception for order not found
exception OrderNotFoundException {
    1: string message
}

// Exception for invalid request
exception InvalidRequestException {
    1: string message
}

// Order service definition
service OrderService {
    // Create a new order
    CreateOrderResponse createOrder(1: CreateOrderRequest request) throws (1: InvalidRequestException e),
    
    // Get order details by ID
    Order getOrder(1: GetOrderRequest request) throws (1: OrderNotFoundException e),
    
    // Update order status
    UpdateOrderStatusResponse updateOrderStatus(1: UpdateOrderStatusRequest request) throws (1: OrderNotFoundException e, 2: InvalidRequestException e),
    
    // List all orders for a customer
    list<Order> getOrdersByCustomer(1: string customer_email) throws (1: InvalidRequestException e),
    
    // Cancel an order
    UpdateOrderStatusResponse cancelOrder(1: i64 order_id) throws (1: OrderNotFoundException e)
}