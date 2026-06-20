from models import Product
from services.order_service import OrderService
from unit_of_work import SqliteUnitOfWork

def main():
    print("--- Enterprise Patterns Demo ---")
    uow = SqliteUnitOfWork("demo.db")
    
    # Seed some products
    with uow:
        print("Seeding database with products...")
        uow.products.add(Product("p1", "Laptop", 1200.00, 10))
        uow.products.add(Product("p2", "Mouse", 25.00, 50))
        uow.products.add(Product("p3", "Keyboard", 75.00, 20))
        
        print("Available products:")
        for p in uow.products.list():
            print(f" - {p.name}: ${p.price} (Stock: {p.stock})")

    # Place an order successfully
    print("\nPlacing an order for 2 Laptops and 1 Mouse...")
    order = OrderService.place_order(
        customer_id="cust_123",
        items=[("p1", 2), ("p2", 1)],
        uow=SqliteUnitOfWork("demo.db")
    )
    
    print(f"Order Status: {order.status}")
    print(f"Order Total: ${order.total}")

    # Verify stock reduction
    with SqliteUnitOfWork("demo.db") as check_uow:
        print("\nVerifying stock after order:")
        for p in check_uow.products.list():
            print(f" - {p.name}: ${p.price} (Stock: {p.stock})")

    # Try to place an order that exceeds stock (should fail and rollback)
    print("\nAttempting to buy 20 Laptops (which exceeds stock)...")
    try:
        OrderService.place_order(
            customer_id="cust_456",
            items=[("p1", 20)],
            uow=SqliteUnitOfWork("demo.db")
        )
    except ValueError as e:
        print(f"Transaction failed: {e}")

    # Verify stock remained the same after failed transaction
    with SqliteUnitOfWork("demo.db") as check_uow:
        print("\nVerifying stock after failed order (should be unchanged):")
        for p in check_uow.products.list():
            print(f" - {p.name}: ${p.price} (Stock: {p.stock})")

if __name__ == "__main__":
    main()
