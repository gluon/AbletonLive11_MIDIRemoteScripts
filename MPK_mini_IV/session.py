from ableton.v3.control_surface.components import SessionComponent as SessionComponentBase

class SessionComponent(SessionComponentBase):

    def set_clip_launch_buttons(self, buttons):
        for row, scene in zip((2, 3, 0, 1), self._scenes):
            for col in range(4):
                button = buttons.get_button(row, col) if buttons else None
                scene.clip_slot(col).set_launch_button(button)
