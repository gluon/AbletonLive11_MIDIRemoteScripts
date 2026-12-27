from ableton.v3.base import listens, nop
from ableton.v3.control_surface.components import SelectedSlotRecordingMethod, ViewBasedRecordingComponent
from ableton.v3.control_surface.controls import ButtonControl
from .suppressible_action_button import is_immediate_release_action_suppressed

class ArrangementRecordButtonControl(ButtonControl):

    class State(ButtonControl.State):
        connect_property = nop


class RecordingComponent(ViewBasedRecordingComponent):
    session_record_button = ButtonControl()
    arrangement_record_button = ArrangementRecordButtonControl(color="Recording.ArrangementRecordOff",
      on_color="Recording.ArrangementRecordOn")

    def __init__(self, *a, **k):
        (super().__init__)(*a, recording_method_type=SelectedSlotRecordingMethod, **k)
        self._RecordingComponent__on_record_mode_changed.subject = self.song

    @session_record_button.released_immediately
    def session_record_button(self, _):
        if not is_immediate_release_action_suppressed(self.session_record_button):
            self._recording_method.trigger_recording()

    @arrangement_record_button.released_immediately
    def arrangement_record_button(self, _):
        if not is_immediate_release_action_suppressed(self.arrangement_record_button):
            self.song.record_mode = not self.song.record_mode

    @listens("record_mode")
    def __on_record_mode_changed(self):
        self.arrangement_record_button.is_on = self.song.record_mode
