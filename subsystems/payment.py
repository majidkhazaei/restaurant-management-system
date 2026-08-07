class Payment:
    def process(self, amount: float, method: str) -> bool:
        if amount < 0:
            print(f"Payment: Invalid amount {amount}.")
            return False
        print(f"Payment: Processing ${amount} via {method}... Success.")
        return True