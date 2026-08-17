from logger import logger


class Reservation:
    """Manages table reservations.

    Stores reservations in memory and checks availability.
    """

    def __init__(self):
        self._reservations = []

    def reserve(self, table_number: int, datetime_str: str, customer_name: str) -> bool:
        """Reserve a table for a specific date and time.

        Args:
            table_number: The table number (positive integer).
            datetime_str: The date and time string (format: "YYYY-MM-DD HH:MM").
            customer_name: The name of the customer.

        Returns:
            True if the reservation was successful, False if the table is already booked or invalid input.
        """
        if not self.is_available(table_number, datetime_str):
            return False

        reservation = {
            "table_number": table_number,
            "datetime": datetime_str,
            "customer_name": customer_name
        }
        self._reservations.append(reservation)
        logger.info(
            f"Reservation: Table {table_number} reserved for {customer_name} at {datetime_str}"
        )
        return True

    def is_available(self, table_number: int, datetime_str: str) -> bool:
        """Check if a table is available at a given date and time.

        Args:
            table_number: The table number.
            datetime_str: The date and time string.

        Returns:
            True if no reservation exists for that table at that time, otherwise False.
        """
        for reservation in self._reservations:
            if reservation["table_number"] == table_number and reservation["datetime"] == datetime_str:
                return False
        return True