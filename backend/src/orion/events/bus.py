from collections import defaultdict
from collections.abc import Awaitable, Callable

from orion.events.types import DomainEvent, EventType

EventHandler = Callable[[DomainEvent], Awaitable[None]]


class EventBus:
    """Small in-process event bus used until Redis or a durable broker is wired in."""

    def __init__(self) -> None:
        self._handlers: dict[EventType, list[EventHandler]] = defaultdict(list)

    def subscribe(self, event_type: EventType, handler: EventHandler) -> None:
        self._handlers[event_type].append(handler)

    async def publish(self, event: DomainEvent) -> None:
        for handler in self._handlers[event.type]:
            await handler(event)
