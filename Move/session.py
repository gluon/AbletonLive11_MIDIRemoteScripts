from ableton.v3.control_surface.components import SessionComponent as SessionComponentBase

class SessionComponent(SessionComponentBase):

    def set_copy_button(self, button):
        super().set_copy_button(button)
        for scene in self._scenes:
            scene.duplicate_button.set_control_element(button)
