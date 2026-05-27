from typing_extensions import TypedDict
from typing import Any

class AgentState(TypedDict):
    usr_query:str
    mongo_query:dict
    collection:str
    is_valid:bool
    raw_result: list[Any]
    final_answer: str
    error:str | None