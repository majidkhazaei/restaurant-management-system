from facade import RestaurantFacade
from exceptions import (
    InvalidOrderError, ItemNotOnMenuError,
    InsufficientStockError, PaymentFailedError,ReservationError
)
from logger import setup_logger

logger=setup_logger(level="debug")

facade = RestaurantFacade()

def test_order(order_items, payment_method, phone):
    try:
        facade.place_order(order_items, payment_method, phone)
        logger.info("✅ Order completed successfully!\n")
    except InvalidOrderError as e:
        logger.error(f"❌ Invalid Order: {e.message}\n")
    except ItemNotOnMenuError as e:
        logger.error(f"❌ Item Error: {e.message}\n")
    except InsufficientStockError as e:
        logger.error(f"❌ Stock Error: {e.message}\n")
    except PaymentFailedError as e:
        logger.error(f"❌ Payment Error: {e.message}\n")
    except Exception as e:
        logger.error(f"❌ Unexpected Error: {e}\n")

def test_reservation(table_number, datetime, customer_name, customer_phone):
    try:
        facade.reserve_table(table_number,datetime,customer_name,customer_phone)
        logger.info('table reservation order completed!\n')
    except ReservationError as e:
        logger.error(f"Reservation Error: {e.message}\n")


# تست رزرو موفق
test_reservation(5, "2025-01-20 19:00", "Ali Reza", "+989123456789")

# تست رزرو تکراری
test_reservation(5, "2025-01-20 19:00", "Sara", "+989123456788")

# تست رزرو میز دیگر در زمان دیگر
test_reservation(3, "2025-01-21 20:00", "Mohammad", "+989123456787")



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
