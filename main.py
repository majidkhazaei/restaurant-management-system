from facade import RestaurantFacade
from exceptions import (
    InvalidOrderError, ItemNotOnMenuError,
    InsufficientStockError, PaymentFailedError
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