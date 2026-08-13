from logger import logger


class Reservation:
    def __init__(self):
        self._reservations = []

    def reserve(self, table_number: int, datetime_str: str, customer_name: str) -> bool:
        if table_number <= 0 or not datetime_str or not customer_name:
            logger.warning("Invalid reservation parameters")
            return False
        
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
        for reservation in self._reservations:
            if reservation["table_number"] == table_number and reservation["datetime"] == datetime_str:
                return False
        return True
