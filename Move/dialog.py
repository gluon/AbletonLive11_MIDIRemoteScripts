from ableton.v3.base import listenable_property
from ableton.v3.control_surface import Component
from ableton.v3.control_surface.display import Renderable

class DialogComponent(Component, Renderable):
    any_dialog_open = listenable_property.managed(False)

    def __init__(self, *a, **k):
        (super().__init__)(*a, name="Dialog", **k)
        self.register_slot(self.application, self._on_dialog_opened, "open_dialog_count")

    def _on_dialog_opened(self):
        self.any_dialog_open = self.application.open_dialog_count > 0
