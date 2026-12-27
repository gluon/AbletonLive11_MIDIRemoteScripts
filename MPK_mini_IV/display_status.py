from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import InputControl, SendValueControl
from .midi import DISPLAY_STATUS_DAW_REPLY_BYTE, DISPLAY_STATUS_DEFAULT_REPLY_BYTE

class DisplayStatusComponent(Component):
    query_control = InputControl()
    reply_control = SendValueControl()

    def __init__(self, *a, **k):
        (super().__init__)(*a, **k)
        self.reply_control.value = DISPLAY_STATUS_DAW_REPLY_BYTE

    def disconnect(self):
        self.reply_control.value = DISPLAY_STATUS_DEFAULT_REPLY_BYTE
        super().disconnect()

    @query_control.value
    def query_control(self, value, _):
        if len(value) == 2:
            self.reply_control.update()
