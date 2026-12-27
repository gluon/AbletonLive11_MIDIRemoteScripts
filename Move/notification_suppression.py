from ableton.v3.base import depends
from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl

class NotificationSuppressionComponent(Component):
    suppress_button = ButtonControl(color="DefaultButton.Back")

    @depends(suppress_notifications=None)
    def __init__(self, suppress_notifications=None, *a, **k):
        (super().__init__)(*a, **k)
        self._suppress_notifications = suppress_notifications

    @suppress_button.pressed
    def suppress_button(self, _):
        self._suppress_notifications()
