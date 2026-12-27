from typing import cast
from ableton.v3.base import depends
from ableton.v3.control_surface.components import DrumGroupComponent as DrumGroupComponentBase
from .suppressible_action_button import suppress_immediate_release_action

class DrumGroupComponent(DrumGroupComponentBase):

    @depends(volume_parameters=None, quantization=None)
    def __init__(self, volume_parameters=None, quantization=None, *a, **k):
        (super().__init__)(*a, matrix_always_listenable=True, **k)
        self._volume_parameters = volume_parameters
        self._quantization = quantization

    def _on_matrix_pressed(self, button):
        pad = self._pad_for_button(button)
        pad_name = cast(str, pad.name)
        if not self._any_modifier_pressed():
            if not self._clipboard.is_copying:
                parameter = pad.chains[0].mixer_device.volume if (pad and pad.chains) else None
                self._volume_parameters.add_parameter(button, parameter)
        if self.select_button.is_pressed:
            if self.mute_button.is_pressed:
                self._do_mute_pad(pad, pad_name)
                return
        if self.select_button.is_pressed:
            if self._quantization.quantize_pitch(pad.note, self.notifications.DrumGroup.Pad.quantize, pad_name):
                return
        super()._on_matrix_pressed(button)
        suppress_immediate_release_action(self.mute_button, self.delete_button)

    def _on_matrix_released(self, button):
        super()._on_matrix_released(button)
        self._volume_parameters.remove_parameter(button)

    def _do_mute_pad(self, pad, pad_name):
        if self._should_solo():
            self._do_solo_pad(pad, pad_name)
        else:
            super()._do_mute_pad(pad, pad_name)

    def _should_solo(self):
        return self.select_button.is_pressed or self.select_button.control_element and self.select_button.control_element.is_locked
