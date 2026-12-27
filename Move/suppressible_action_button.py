from ableton.v3.control_surface import PrioritizedResource
from ableton.v3.control_surface.elements import ButtonElement

def suppress_immediate_release_action(*controls):
    for control in controls:
        if isinstance(control.control_element, SuppressibleActionButtonElement):
            control.control_element.is_immediate_release_action_suppressed = True


def is_immediate_release_action_suppressed(control):
    if isinstance(control.control_element, SuppressibleActionButtonElement):
        return control.control_element.is_immediate_release_action_suppressed
    return False


class SuppressibleActionButtonElement(ButtonElement):

    def __init__(self, *a, **k):
        (super().__init__)(*a, **k, **{"resource_type": PrioritizedResource})
        self._is_immediate_release_action_suppressed = False

    @property
    def is_immediate_release_action_suppressed(self):
        return self._is_immediate_release_action_suppressed

    @is_immediate_release_action_suppressed.setter
    def is_immediate_release_action_suppressed(self, suppress):
        self._is_immediate_release_action_suppressed = suppress

    def receive_value(self, value):
        if value:
            self._is_immediate_release_action_suppressed = False
        super().receive_value(value)
