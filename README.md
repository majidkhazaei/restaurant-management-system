
# 🍽️ Restaurant Management System

A modular, event-driven restaurant management system built with Python, demonstrating clean architecture, design patterns, and software engineering best practices.

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)](https://github.com/yourusername/restaurant-system)

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Design Patterns Used](#-design-patterns-used)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Running Tests](#-running-tests)
- [API Documentation](#-api-documentation)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 📌 Overview

This project is a **Restaurant Management System** that coordinates multiple subsystems:

- **Inventory** – Manages stock of food items.
- **Payment** – Processes payments via various methods.
- **Kitchen** – Simulates food preparation.
- **Notifier** – Sends SMS notifications to customers.
- **Reservation** – Handles table reservations.

The system is built with a clean, modular architecture that separates concerns, making it easy to extend, test, and maintain.

---

## ✨ Key Features

- ✅ **Place orders** – Validate stock, calculate total, process payment, and dispatch to kitchen.
- ✅ **Reserve tables** – Check availability and confirm reservations.
- ✅ **Event-driven notifications** – SMS alerts and logging via the Observer pattern.
- ✅ **Singleton facade** – Single point of access with global state management.
- ✅ **Dependency Injection** – High testability and loose coupling.
- ✅ **Custom exceptions** – Clear, typed error handling.
- ✅ **Professional logging** – Using Python's `logging` module.
- ✅ **Comprehensive unit tests** – With `unittest` and `unittest.mock`.
- ✅ **Full type hints & documentation** – Self-documenting, IDE-friendly code.

---

## 🧩 Design Patterns Used

| Pattern | Implementation |
|---------|----------------|
| **Facade** | `RestaurantFacade` provides a unified interface |
| **Observer** | `EventManager` with subscribers for order/reservation events |
| **Singleton** | `RestaurantFacade` using `__new__` and `_instance` |
| **Dependency Injection** | Subsystems are injected via `__init__` |
| **Factory Method** | Default subsystem creation in `RestaurantFacade.__init__` |
| **Chain of Responsibility** | Order validation pipeline (validation → stock → payment → kitchen) |
| **Registry** | `EventManager._listeners` maps event types to callables |

---

## 📁 Project Structure

```
restaurant_system/
│
├── subsystems/
│   ├── inventory.py          # Stock management
│   ├── payment.py            # Payment processing
│   ├── kitchen.py            # Food preparation simulation
│   ├── notifier.py           # SMS/email notifications
│   └── reservation.py        # Table reservation management
│
├── event_manager.py          # Observer pattern (Subject)
├── facade.py                 # RestaurantFacade (Singleton + DI)
├── exceptions.py             # Custom exceptions
├── logger.py                 # Logging configuration
├── models.py                 # Data models (TypedDict)
├── main.py                   # Entry point with test scenarios
│
└── tests/
    ├── test_inventory.py
    ├── test_payment.py
    ├── test_reservation.py
    ├── test_event_manager.py
    └── test_facade.py
```

## 🔧 Installation

### Prerequisites
- Python 3.10 or higher
- `git` (optional, for cloning)

### Steps

1. **Clone the repository** (or download the source code):
   ```bash
   git clone https://github.com/yourusername/restaurant-system.git
   cd restaurant-system
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Linux/Mac
   # or
   venv\Scripts\activate         # On Windows
   ```

3. **Install dependencies** (none required; this project uses only the standard library):
   ```bash
   pip install -r requirements.txt   # if you have one, otherwise skip
   ```

4. **Run the application**:
   ```bash
   python main.py
   ```

---

## 🚀 Usage

### Basic Example

```python
from facade import RestaurantFacade
from logger import setup_logger

logger = setup_logger(level="DEBUG")
facade = RestaurantFacade()

# Place an order
order = [{"item": "pizza", "quantity": 2}, {"item": "cola", "quantity": 1}]
facade.place_order(order, "credit", "+989123456789")

# Reserve a table
facade.reserve_table(5, "2025-01-20 19:00", "Ali Reza", "+989123456789")
```

### With Custom Subsystems (Dependency Injection)

```python
from subsystems.inventory import Inventory
from subsystems.payment import Payment
# ... etc.

custom_inventory = Inventory({"pizza": 10, "cola": 20})
custom_payment = Payment()

facade = RestaurantFacade(
    inventory=custom_inventory,
    payment=custom_payment
)
# Now use facade as usual
```

---

## 🧪 Running Tests

Run all tests with:
```bash
python -m unittest discover -v
```

Expected output:
```
test_check_stock_success (test_inventory.TestInventory) ... ok
test_place_order_success (test_facade.TestFacade) ... ok
...
----------------------------------------------------------------------
Ran 22 tests in 0.010s
OK
```

---

## 📚 API Documentation

### `RestaurantFacade`

#### `place_order(order_items, payment_method, customer_phone) -> bool`

Places a new order.

- **Args**:
  - `order_items`: `List[OrderItem]` – list of items with `item` and `quantity`
  - `payment_method`: `str` – "credit", "cash", or "wallet"
  - `customer_phone`: `str` – phone number for SMS notification
- **Returns**: `True` on success
- **Raises**: `InvalidOrderError`, `ItemNotOnMenuError`, `InsufficientStockError`, `PaymentFailedError`, `RestaurantError`

#### `reserve_table(table_number, datetime, customer_name, customer_phone="") -> bool`

Reserves a table.

- **Args**:
  - `table_number`: `int` – table number
  - `datetime`: `str` – date/time in "YYYY-MM-DD HH:MM" format
  - `customer_name`: `str` – name of customer
  - `customer_phone`: `str` – optional phone for notification
- **Returns**: `True` on success
- **Raises**: `ReservationError`

### `EventManager`

#### `subscribe(event_type, listener)`

Registers a listener (callable) for an event.

#### `notify(event_type, data)`

Publishes an event; all registered listeners are invoked.

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository.
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** with tests.
4. **Run tests** to ensure everything passes.
5. **Commit** and **push**:
   ```bash
   git commit -m "feat: add your feature"
   git push origin feature/your-feature-name
   ```
6. **Open a Pull Request**.

Please ensure:
- All tests pass (`python -m unittest discover`)
- Code follows PEP 8 style
- New features are covered by unit tests
- Documentation is updated if needed

---

## 📄 License

This project is licensed under the **MIT License**.  
See the [LICENSE](LICENSE) file for details.

---

## 📬 Contact

**Majid Khazaei**  
- 📧 Email: `majidtriste1@gmail.com`  
- 🔗 LinkedIn: [linkedin.com/in/majid-khazaei-dev](https://www.linkedin.com/in/majid-khazaei-dev)  
- 🐙 GitHub: [github.com/majidkhazaei](https://github.com/majidkhazaei)

---

## 🌟 Acknowledgments

- The **Facade** pattern inspired by the original example.
- Special thanks to the Python community for excellent documentation and tools.
- All contributors who helped review and improve this project.

---

## 📊 Status

- ✅ Core features implemented
- ✅ 100% test coverage (core modules)
- ✅ Documentation complete
- 🔄 Planned enhancements:
  - Async/Await support
  - Persistent storage (database)
  - Configuration via YAML/JSON
  - Plugin system

---

**Built with ❤️ and Python.**
