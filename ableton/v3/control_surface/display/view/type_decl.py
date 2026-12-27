from typing import Callable, TypeVar
from ..state import State
from ..type_decl import ContentType
NotificationDataType = TypeVar("NotificationDataType")
RenderNotification = Callable[([State, NotificationDataType], ContentType)]
