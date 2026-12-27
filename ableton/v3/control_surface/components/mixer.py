from functools import partial
from itertools import zip_longest
from ...base import depends, letter_to_index, listens
from .. import Component
from ..controls import MappedControl
from . import ChannelStripComponent
from .send_index_control import SendIndexControlComponent

class MixerComponent(Component):
    prehear_volume_control = MappedControl()
    crossfader_control = MappedControl()

    @depends(session_ring=None, target_track=None)
    def __init__(self, name='Mixer', session_ring=None, target_track=None, channel_strip_component_type=None, send_index_control_component_type=None, target_can_be_master=True, *a, **k):
        (super().__init__)(*a, name=name, **k)
        self._target_track = target_track
        self._provider = session_ring
        self._MixerComponent__on_offset_changed.subject = self._provider
        self.register_slot(self._provider, self._reassign_tracks, "tracks")
        self._send_controls = None
        self._channel_strip_component_type = channel_strip_component_type or ChannelStripComponent
        self._channel_strips = [self._create_channel_strip() for _ in range(self._provider.num_tracks)]
        self._reassign_tracks()
        self._target_can_be_master = target_can_be_master
        self._target_strip = self._create_channel_strip(is_target=True)
        self.register_slot(target_track, self._update_target_strip, "target_track")
        self._update_target_strip()
        self._master_strip = self._create_channel_strip(is_master=True)
        self._master_strip.set_track(self.song.master_track)
        send_index_control_component_type = send_index_control_component_type or SendIndexControlComponent
        self._send_index_control = send_index_control_component_type(parent=self)
        self.register_slot(self._send_index_control, self._on_send_index_changed, "send_index")

    def channel_strip(self, index):
        return self._channel_strips[index]

    @property
    def master_strip(self):
        return self._master_strip

    @property
    def target_strip(self):
        return self._target_strip

    @property
    def num_send_controls_per_strip(self):
        if self._send_controls:
            return self._send_controls.height()
        return 1

    def set_prehear_volume_control(self, control):
        self.prehear_volume_control.set_control_element(control)

    def set_crossfader_control(self, control):
        self.crossfader_control.set_control_element(control)

    def set_cycle_send_index_button(self, button):
        self._send_index_control.cycle_send_index_button.set_control_element(button)

    def set_prev_send_index_button(self, button):
        self._send_index_control.prev_send_index_button.set_control_element(button)

    def set_next_send_index_button(self, button):
        self._send_index_control.next_send_index_button.set_control_element(button)

    def set_shift_button(self, button):
        for strip in self._channel_strips:
            strip.shift_button.set_control_element(button)

    def set_send_controls(self, controls):
        self._send_controls = controls
        self._clear_send_controls()
        if controls:
            for (x, strip) in enumerate(self._channel_strips):
                send_controls = tuple((controls.get_button(y, x) for y in range(controls.height())))
                if self._send_index_control.send_index is None:
                    strip.send_controls.set_control_element(send_controls)
                else:
                    strip.send_controls.set_control_element((None, ) * self._send_index_control.send_index + send_controls)
                strip.update()

        self._send_index_control.set_increment_size(self.num_send_controls_per_strip)

    def _clear_send_controls(self):
        for strip in self._channel_strips:
            for control in strip.send_controls:
                control.set_control_element(None)

    def __getattr__(self, name):
        if name.startswith("set_master_track"):
            return partial(self._set_master_or_target_strip_control, self._master_strip, name.replace("set_master_track_", ""))
        if name.startswith("set_target_track"):
            if "send" in name and not name.endswith("send_controls"):
                return partial(self._set_target_strip_indexed_send_control, letter_to_index(name.split("_")[-2]))
            return partial(self._set_master_or_target_strip_control, self._target_strip, name.replace("set_target_track_", ""))
        if "send" in name and not name.endswith("send_controls"):
            return partial(self._set_indexed_send_controls, letter_to_index(name.split("_")[-2]))
        if name.startswith("set"):
            return partial(self._set_strip_controls, name[4:-1])
        raise AttributeError

    @staticmethod
    def _set_master_or_target_strip_control(strip, name, control):
        getattr(strip, name).set_control_element(control)

    def _set_target_strip_indexed_send_control(self, send_index, control):
        self._target_strip.set_indexed_send_control(control, send_index)

    def _set_indexed_send_controls(self, send_index, controls):
        for (strip, control) in zip_longest(self._channel_strips, controls or []):
            strip.set_indexed_send_control(control, send_index)

    def _set_strip_controls(self, name, controls):
        for (strip, control) in zip_longest(self._channel_strips, controls or []):
            getattr(strip, name).set_control_element(control)

    def cycle_send_index(self):
        self._send_index_control.cycle_send_index()

    def _on_send_index_changed(self):
        self.set_send_controls(self._send_controls)

    @listens("offset")
    def __on_offset_changed(self, *_):
        self._reassign_tracks()

    def _reassign_tracks(self):
        for (track, channel_strip) in zip(self._provider.tracks, self._channel_strips):
            channel_strip.set_track(track)

    def _update_target_strip(self):
        target_track = self._target_track.target_track
        if self._target_can_be_master or target_track != self.song.master_track:
            self._target_strip.set_track(target_track)
        else:
            self._target_strip.set_track(None)

    def update(self):
        super().update()
        if self.is_enabled():
            master_track = self.song.master_track
            self.prehear_volume_control.mapped_parameter = master_track.mixer_device.cue_volume
            self.crossfader_control.mapped_parameter = master_track.mixer_device.crossfader
        else:
            self.prehear_volume_control.mapped_parameter = None
            self.crossfader_control.mapped_parameter = None

    def _create_channel_strip(self, is_master=False, is_target=False):
        return self._channel_strip_component_type(parent=self)
