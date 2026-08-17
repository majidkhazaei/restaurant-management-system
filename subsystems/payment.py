class Payment:
    """Handles payment processing."""

    def process(self, amount: float, method: str) -> bool:
        """Process a payment transaction.

        Args:
            amount: The total amount to charge (must be non-negative).
            method: The payment method (e.g., "credit", "cash", "wallet").

        Returns:
            True if the payment is successful, False if amount is negative.
        """
        if amount < 0:
            print(f"Payment: Invalid amount {amount}.")
            return False
        print(f"Payment: Processing ${amount} via {method}... Success.")
        return True