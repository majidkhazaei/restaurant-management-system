class Notifier:
    """Handles sending notifications (e.g., SMS)."""

    def send(self, message: str, recipient: str) -> None:
        """Send a notification message to a recipient.

        Args:
            message: The message text.
            recipient: The recipient identifier (e.g., phone number or email).
        """
        print(f"Notifier: Sending SMS to {recipient} -> {message}")