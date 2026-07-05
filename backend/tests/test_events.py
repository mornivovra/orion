from orion.events import DomainEvent, EventBus, EventType


async def _record_event(seen: list[DomainEvent], event: DomainEvent) -> None:
    seen.append(event)


async def test_event_bus_dispatches_to_subscribers() -> None:
    seen: list[DomainEvent] = []
    bus = EventBus()
    bus.subscribe(EventType.email_received, lambda event: _record_event(seen, event))

    event = DomainEvent(type=EventType.email_received, aggregate_id="msg_1")
    await bus.publish(event)

    assert seen == [event]
