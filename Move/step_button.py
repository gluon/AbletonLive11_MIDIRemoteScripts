from ableton.v3.base import listens
from ableton.v3.control_surface.elements import ComboElement, ComplexColor, SimpleColor
from ableton.v3.control_surface.midi import CC_STATUS

def send_icon_message(interface, value, channel=0):
    interface.send_midi((CC_STATUS + channel, interface.original_identifier(), value))


class ColorWithIcon:
    pass


class ColorWithSimpleIcon(ColorWithIcon, SimpleColor):
    pass


class ColorWithAnimatedIcon(ColorWithIcon, ComplexColor):

    @property
    def midi_value(self):
        return self._color_parts[1].value

    def draw(self, interface):
        interface.send_value(self._color_parts[1].value)
        for part in self._color_parts:
            send_icon_message(interface, (part.value), channel=(part.channel or 0))


class StepButtonComboElement(ComboElement):
    _pressed_controls = []

    def __init__(self, mute_button=None, *a, **k):
        (super().__init__)(*a, is_private=True, **k)
        self._last_icon_color_or_value = None
        self._mute_button = mute_button
        self._StepButtonComboElement__on_mute_button_value.subject = mute_button
        self._StepButtonComboElement__on_wrapped_control_value.subject = self._wrapped_control

    def disconnect(self):
        self._remove_from_pressed_controls()
        self._mute_button = None
        super().disconnect()

    def reset(self):
        self._show_icon(False)
        super().reset()

    def clear_send_cache(self):
        self._last_icon_color_or_value = None
        super().clear_send_cache()

    def set_light(self, value):
        color = self.wrapped_control._skin[value]
        if self._combo_is_on():
            self.wrapped_control.set_light(value)
            self._show_icon(bool(color.midi_value), color)
        else:
            self._show_icon(isinstance(color, ColorWithIcon), color)

    def _show_icon(self, show, color=None):
        is_animated = isinstance(color, ColorWithAnimatedIcon)
        color_or_value = color if is_animated else 127 if show else 0
        if color_or_value != self._last_icon_color_or_value:
            if is_animated:
                color_or_value.draw(self.wrapped_control)
            else:
                send_icon_message(self._wrapped_control, color_or_value)
            self._last_icon_color_or_value = color_or_value

    def __bool__(self):
        return True

    def _combo_is_on(self):
        return super()._combo_is_on() and not self._mute_button.is_pressed() and not StepButtonComboElement._pressed_controls

    def _append_to_pressed_controls(self):
        if self._wrapped_control not in StepButtonComboElement._pressed_controls:
            StepButtonComboElement._pressed_controls.append(self._wrapped_control)

    def _remove_from_pressed_controls(self):
        if self._wrapped_control in StepButtonComboElement._pressed_controls:
            StepButtonComboElement._pressed_controls.remove(self._wrapped_control)

    @listens("value")
    def __on_wrapped_control_value(self, value):
        if value and not self._combo_is_on():
            self._append_to_pressed_controls()
        elif value == 0:
            self._remove_from_pressed_controls()

    @listens("value")
    def __on_mute_button_value(self, value):
        if value:
            self._enforce_control_invariant()
