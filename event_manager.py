from typing import List, Callable, Dict, Any
from logger import logger


class EventManager:
    """Manages event subscription and notification (Observer pattern).

    Acts as a Subject that allows listeners (callables) to subscribe to specific
    event types. When an event is published, all subscribed listeners are invoked.
    """

    def __init__(self):
        """Initialize an empty listener registry."""
        self._listeners: Dict[str, List[Callable]] = {}

    def subscribe(self, event_type: str, listener: Callable) -> None:
        """Register a listener for a specific event type.

        Args:
            event_type: The name of the event.
            listener: A callable that will be invoked when the event occurs.
        """
        if event_type not in self._listeners:
            self._listeners[event_type] = []

        self._listeners[event_type].append(listener)

        listener_name = getattr(listener, "__name__", repr(listener))
        logger.debug(
            f"Listener {listener_name} subscribed to {event_type}"
        )

    def unsubscribe(self, event_type: str, listener: Callable) -> None:
        """Unregister a listener for a specific event type.

        Args:
            event_type: The name of the event.
            listener: The listener to remove.
        """
        if event_type in self._listeners:
            self._listeners[event_type].remove(listener)

    def notify(self, event_type: str, data: Dict[str, Any]) -> None:
        """Publish an event and notify all subscribed listeners.

        Args:
            event_type: The name of the event.
            data: A dictionary of data to pass to each listener.
        """
        if event_type in self._listeners:
            for listener in self._listeners[event_type]:
                try:
                    listener(data)
                except Exception as e:
                    listener_name = getattr(listener, "__name__", repr(listener))
                    logger.error(
                        f"Error in listener {listener_name}: {e}"
                    )