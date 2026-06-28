from dataclasses import dataclass, field

@dataclass
class BasicCard:
    question: str
    answer: str
    tags: list[str] = field(default_factory=list)

@dataclass
class ClozeCard:
    text: str
    extra: str = ""
    tags: list[str] = field(default_factory=list)