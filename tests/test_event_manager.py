import unittest
from unittest.mock import Mock, patch
from event_manager import EventManager


class TestEventManager(unittest.TestCase):
    def setUp(self):
        self.manager = EventManager()

    def test_subscribe_and_notify(self):
        mock_listener = Mock()
        self.manager.subscribe("test_event", mock_listener)
        self.manager.notify("test_event", {"key": "value"})
        mock_listener.assert_called_once_with({"key": "value"})

    def test_multiple_listeners(self):
        listener1 = Mock()
        listener2 = Mock()
        self.manager.subscribe("test_event", listener1)
        self.manager.subscribe("test_event", listener2)
        self.manager.notify("test_event", {})
        listener1.assert_called_once()
        listener2.assert_called_once()

    @patch("event_manager.logger")
    def test_listener_error_handling(self, mock_logger):
        def failing_listener(data):
            raise ValueError("Test error")

        good_listener = Mock()

        self.manager.subscribe("test_event", failing_listener)
        self.manager.subscribe("test_event", good_listener)
        self.manager.notify("test_event", {})

        good_listener.assert_called_once()
        mock_logger.error.assert_called_once()