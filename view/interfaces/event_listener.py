from abc import ABC, abstractmethod

class EventListener(ABC):
    @abstractmethod
    def handle_event(self, event_name: str, payload: dict):
        pass