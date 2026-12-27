from ableton.v3.control_surface.components import GRID_RESOLUTIONS as RESOLUTIONS_BASE
from ableton.v3.control_surface.components import StepSequenceComponent as StepSequenceComponentBase
from ableton.v3.control_surface.components.bar_based_sequence import PlayheadComponent
from .loop_selector import LoopSelectorComponent
from .note_editor import NoteEditorComponent
from .note_settings import NoteSettingsComponent
GRID_RESOLUTIONS = tuple(reversed(RESOLUTIONS_BASE[:-3]))
DEFAULT_GRID_RESOLUTION_INDEX = 1

class StepSequenceComponent(StepSequenceComponentBase):

    def __init__(self, *a, **k):
        (super().__init__)(*a, note_editor_component_type=NoteEditorComponent, loop_selector_component_type=LoopSelectorComponent, playhead_component_type=PlayheadComponent, playhead_notes=list(range(16, 32)), playhead_triplet_notes=[16,17,18,20,21,22,24,25,26,28,29,30], **k)
        self._note_settings = NoteSettingsComponent((self._note_editor), parent=self)
        self._playhead.set_note_editor(self._note_editor)

    @property
    def note_settings(self):
        return self._note_settings

    def set_duration_encoder(self, encoder):
        self._note_settings.set_duration_encoder(encoder)

    def set_duration_encoder_touch(self, button):
        self._note_settings.duration_encoder_touch.set_control_element(button)

    def set_transpose_up_button(self, button):
        self._note_settings.transpose_up_button.set_control_element(button)

    def set_transpose_down_button(self, button):
        self._note_settings.transpose_down_button.set_control_element(button)

    def set_nudge_coarse_left_button(self, button):
        self._note_settings.nudge_coarse_left_button.set_control_element(button)

    def set_nudge_coarse_right_button(self, button):
        self._note_settings.nudge_coarse_right_button.set_control_element(button)

    def set_nudge_fine_left_button(self, button):
        self._note_settings.nudge_fine_left_button.set_control_element(button)

    def set_nudge_fine_right_button(self, button):
        self._note_settings.nudge_fine_right_button.set_control_element(button)

    def set_prev_bank_button(self, button):
        self._loop_selector.prev_bank_button.set_control_element(button)

    def set_next_bank_button(self, button):
        self._loop_selector.next_bank_button.set_control_element(button)
