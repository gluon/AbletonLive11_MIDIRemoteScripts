from typing import List, Optional
from ..state import State

def suppress_notifications(state: State, exclude: Optional[List[str]]=None):
    if exclude is None:
        exclude = []
    for notification in getattr(state, "_notifications", set()) - set(exclude):
        state.set_delayed(notification, None, None)
