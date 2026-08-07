class Notifier:
    def send(self, message: str, recipient: str) -> None:
        print(f"Notifier: Sending SMS to {recipient} -> {message}")