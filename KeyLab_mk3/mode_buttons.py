from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl
from ableton.v3.control_surface.display import Renderable

class ModeButtonsComponent(Component, Renderable):
    device_button = ButtonControl()
    mixer_button = ButtonControl()

    def __init__(self, *a, **k):
        (super().__init__)(*a, name="Mode_Buttons", **k)
