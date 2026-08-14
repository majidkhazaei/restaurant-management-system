from typing import List, Callable, Dict, Any
from logger import logger


class EventManager:
    def __init__(self):
        self._listeners: Dict[str, List[Callable]] = {}

    def subscribe(self, event_type: str, listener: Callable) -> None:
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(listener)
        logger.debug(f"Listener {listener.__name__} subscribed to {event_type}")

    def unsubscribe(self, event_type: str, listener: Callable) -> None:
        if event_type in self._listeners:
            self._listeners[event_type].remove(listener)

    def notify(self, event_type: str, data: Dict[str, Any]) -> None:
        if event_type in self._listeners:
            for listener in self._listeners[event_type]:
                try:
                    listener(data)
                except Exception as e:
                    logger.error(f"Error in listener {listener.__name__}: {e}")
