from typing import Dict, TypedDict, NotRequired

class Context(TypedDict):
    name: str
    age: int
    skills: list[str]
    message: NotRequired[str]