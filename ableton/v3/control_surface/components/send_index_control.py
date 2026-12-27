from ...base import ASCII_A, clamp, listenable_property, listens
from .. import Component
from ..controls import ButtonControl
from ..display import Renderable

class SendIndexControlComponent(Component, Renderable):
    cycle_send_index_button = ButtonControl(color="Mixer.CycleSendIndex",
      pressed_color="Mixer.CycleSendIndexPressed")
    prev_send_index_button = ButtonControl(color="Mixer.IncrementSendIndex",
      pressed_color="Mixer.IncrementSendIndexPressed")
    next_send_index_button = ButtonControl(color="Mixer.IncrementSendIndex",
      pressed_color="Mixer.IncrementSendIndexPressed")

    def __init__(self, name='Send_Index_Control', *a, **k):
        (super().__init__)(*a, name=name, **k)
        self._cycle_size = 1
        self._increment_size = 1
        self._send_index = 0
        self._SendIndexControlComponent__on_return_tracks_changed.subject = self.song
        self._SendIndexControlComponent__on_return_tracks_changed()

    @listenable_property
    def num_sends(self):
        return len(self.song.return_tracks)

    @listenable_property
    def send_index(self):
        return self._send_index

    @send_index.setter
    def send_index(self, index):
        if index is not None:
            index = clamp(index, 0, self.num_sends - 1)
        if self._send_index != index:
            self._send_index = index
            self._update_send_index_buttons()
            self.notify_send_index()

    def set_cycle_size(self, size):
        self._cycle_size = size

    def set_increment_size(self, size):
        self._increment_size = size
        self._update_send_index_buttons()

    @cycle_send_index_button.pressed
    def cycle_send_index_button(self, _):
        self.cycle_send_index()

    @prev_send_index_button.pressed
    def prev_send_index_button(self, _):
        self.increment_send_index(-self._increment_size)

    @next_send_index_button.pressed
    def next_send_index_button(self, _):
        self.increment_send_index(self._increment_size)

    def increment_send_index(self, delta, range_name='Send'):
        if self.can_increment_send_index(delta):
            self.send_index += delta
            self._notify_send_range(range_name)

    def can_increment_send_index(self, delta):
        return self.num_sends and (delta < 0 < self._send_index or delta + self._send_index in range(self.num_sends))

    def cycle_send_index(self, range_name='Send'):
        num_sends = self.num_sends
        if num_sends:
            if self._send_index < num_sends - self._cycle_size:
                new_index = self._send_index + self._cycle_size
            else:
                new_index = 0
            self.send_index = self._quantize_to_cycle_size(new_index)
            self._notify_send_range(range_name)

    def _quantize_to_cycle_size(self, value):
        value = clamp(value, 0, self.num_sends - 1)
        if value % self._cycle_size != 0:
            value = value // self._cycle_size * self._cycle_size
        return value

    def _update_send_index(self):
        num_sends = self.num_sends
        if self._send_index is not None:
            self.send_index = self._send_index if num_sends > 0 else None
        else:
            self.send_index = 0 if num_sends > 0 else None

    def _update_send_index_buttons(self):
        self.cycle_send_index_button.enabled = self.num_sends
        self.prev_send_index_button.enabled = self.can_increment_send_index(-self._increment_size)
        self.next_send_index_button.enabled = self.can_increment_send_index(self._increment_size)

    def _notify_send_range(self, range_name):
        first_letter = chr(ASCII_A + self._send_index).upper()
        last_letter = chr(ASCII_A + min(self._send_index + self._cycle_size, self.num_sends) - 1).upper()
        if self._cycle_size == 1 or first_letter == last_letter:
            self.notify(self.notifications.controlled_range, range_name, first_letter)
        else:
            self.notify(self.notifications.controlled_range, range_name, "{} - {}".format(first_letter, last_letter))

    @listens("return_tracks")
    def __on_return_tracks_changed(self):
        self._update_send_index()
        self._update_send_index_buttons()
        self.notify_num_sends()
