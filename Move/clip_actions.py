from ableton.v3.control_surface.components import ClipActionsComponent as ClipActionsComponentBase
from ableton.v3.control_surface.controls import ButtonControl
from ableton.v3.live import action
from .suppressible_action_button import is_immediate_release_action_suppressed

class ClipActionsComponent(ClipActionsComponentBase):
    delete_button = ButtonControl(color=None)
    duplicate_button = ButtonControl(color=None)

    @delete_button.released_immediately
    def delete_button(self, _):
        if not is_immediate_release_action_suppressed(self.delete_button):
            clip = self._target_track.target_clip
            if action.delete(clip):
                self.notify(self.notifications.Clip.delete, "Clip")
            else:
                self.notify(self.notifications.Clip.error_delete_empty_slot)

    @duplicate_button.released_immediately
    def duplicate_button(self, _):
        if not self.any_clipboard_has_content:
            if not is_immediate_release_action_suppressed(self.duplicate_button):
                clip = self._target_track.target_clip
                if action.duplicate_clip_special(clip):
                    self.notify(self.notifications.Clip.duplicate, "Clip")

    def _update_delete_button(self):
        pass

    def _update_duplicate_button(self):
        pass
