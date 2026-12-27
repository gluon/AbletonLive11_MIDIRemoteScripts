from typing import Callable, TypeVar
from ..state import State
from ..type_decl import Event
EventSignalDataType = TypeVar("EventSignalDataType")
EventSignalFn = Callable[([State, Event], EventSignalDataType)]
