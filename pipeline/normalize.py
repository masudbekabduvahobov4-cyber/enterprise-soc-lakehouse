from dataclasses import dataclass


@dataclass
class Event:
    source: str
    entity: str
    signal: str


def normalize_lines(source: str, lines: list[str]) -> list[Event]:
    events: list[Event] = []
    for line in lines:
        parts = line.strip().split()
        if len(parts) >= 2:
            events.append(Event(source=source, entity=parts[0], signal=parts[1]))
    return events
