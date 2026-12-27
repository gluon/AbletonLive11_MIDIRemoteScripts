from ableton.v3.control_surface.components import SlicedSimplerComponent as SlicedSimplerComponentBase
from .suppressible_action_button import suppress_immediate_release_action

class SlicedSimplerComponent(SlicedSimplerComponentBase):

    def _on_matrix_pressed(self, button):
        super()._on_matrix_pressed(button)
        suppress_immediate_release_action(self.delete_button)
