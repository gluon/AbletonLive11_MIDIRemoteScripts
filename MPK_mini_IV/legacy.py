from ableton.v3.base import depends
from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl

class LegacyComponent(Component):
    main_mode_button = ButtonControl(color=None)

    @depends(show_message=None)
    def __init__(self, show_message=None, *a, **k):
        (super().__init__)(*a, name="Legacy", **k)
        self._show_message = show_message

    @main_mode_button.pressed
    def main_mode_button(self, _):
        self._show_message("Firmware update required to use the Live integration.")
