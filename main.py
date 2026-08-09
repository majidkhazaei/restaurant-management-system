from facade import RestaurantFacade
from exceptions import (
    InvalidOrderError, ItemNotOnMenuError,
    InsufficientStockError, PaymentFailedError
)

facade = RestaurantFacade()

def test_order(order_items, payment_method, phone):
    try:
        facade.place_order(order_items, payment_method, phone)
        print("✅ Order completed successfully!\n")
    except InvalidOrderError as e:
        print(f"❌ Invalid Order: {e.message}\n")
    except ItemNotOnMenuError as e:
        print(f"❌ Item Error: {e.message}\n")
    except InsufficientStockError as e:
        print(f"❌ Stock Error: {e.message}\n")
    except PaymentFailedError as e:
        print(f"❌ Payment Error: {e.message}\n")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}\n")

# تست موفق
test_order(
    [{"item": "pizza", "quantity": 2}, {"item": "cola", "quantity": 1}],
    "credit",
    "+989123456789"
)

# تست کمبود موجودی
test_order(
    [{"item": "pizza", "quantity": 10}],
    "credit",
    "+989123456789"
)

# تست آیتم ناموجود
test_order(
    [{"item": "sushi", "quantity": 1}],
    "credit",
    "+989123456789"
)