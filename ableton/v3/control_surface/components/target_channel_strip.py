from functools import partial
from ...base import depends, letter_to_index
from . import ChannelStripComponent, SendIndexControlComponent

class TargetChannelStripComponent(ChannelStripComponent):

    @depends(target_track=None)
    def __init__(self, name='Target_Channel_Strip', target_track=None, send_range_name='Send', *a, **k):
        (super().__init__)(*a, name=name, **k)
        self._target_track = target_track
        self._send_range_name = send_range_name
        self._send_controls = []
        self._send_index_control = SendIndexControlComponent(parent=self)
        self.register_slot(self._send_index_control, self._update_send_controls, "send_index")
        self.register_slot(self._target_track, self._update_target_track, "target_track")
        self._update_target_track()

    def set_send_controls(self, controls):
        self._send_controls = controls or []
        if controls:
            size = controls.width() * controls.height()
            self._send_index_control.set_cycle_size(size)
            self._send_index_control.set_increment_size(size)
        self._update_send_controls()

    def set_cycle_send_index_button(self, button):
        self._send_index_control.cycle_send_index_button.set_control_element(button)

    def set_prev_send_index_button(self, button):
        self._send_index_control.prev_send_index_button.set_control_element(button)

    def set_next_send_index_button(self, button):
        self._send_index_control.next_send_index_button.set_control_element(button)

    def cycle_send_index(self):
        self._send_index_control.cycle_send_index(range_name=(self._send_range_name))

    def _set_indexed_send_control(self, send_index, control):
        self.set_indexed_send_control(control, send_index)

    def __getattr__(self, name):
        if "send" in name:
            if not name.endswith("send_controls"):
                return partial(self._set_indexed_send_control, letter_to_index(name.split("_")[-2]))
        raise AttributeError

    def _update_target_track(self):
        self.set_track(self._target_track.target_track)

    def _update_send_controls(self):
        if self._send_index_control.send_index is None:
            self.send_controls.set_control_element(self._send_controls)
        else:
            self.send_controls.set_control_element([
             None] * self._send_index_control.send_index + list(self._send_controls))
            self.update()
