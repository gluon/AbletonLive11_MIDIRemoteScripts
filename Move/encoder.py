from ableton.v3.base import clamp, listens, nop
from ableton.v3.control_surface.elements import EncoderElement as EncoderElementBase
from ableton.v3.control_surface.midi import SYSEX_END
from ableton.v3.live import find_parent_track, liveobj_valid, normalized_parameter_value
from .colors import COLOR_INDEX_TO_MOVE_INDEX, COLOR_TABLE, adjust_hsv_brightness, hex_to_hsv, rgb_to_move
from .midi import ENCODER_LED_HEADER
DEFAULT_LED_COLOR = hex_to_hsv(16777215)
AUTOMATED_LED_COLOR = hex_to_hsv(16711680)
DRY_WET_PARAMETER_NAMES = ('Dry/Wet', 'Dry Wet')

def calculate_minimum_parameter_value(brightness):
    if brightness <= 25:
        return 0.12
    if brightness >= 126:
        return 0.03
    return 0.06


class MoveEncoderElement(EncoderElementBase):

    def _set_sensitivity(self, use_fine_grain):
        super()._set_sensitivity(use_fine_grain or self._sensitivity_modifier.is_locked)


class ColoredEncoderElement(MoveEncoderElement):

    def __init__(self, identifier, *a, **k):
        (super().__init__)(identifier, *a, **k)
        self._base_led_color = DEFAULT_LED_COLOR
        self._track = None
        self._send_message_generator = lambda *values: ENCODER_LED_HEADER + (identifier,) + tuple(values) + (SYSEX_END,)
        self._do_send_value = nop
        self._minimum_parameter_value = calculate_minimum_parameter_value(0)
        self._has_soft_connection = True

    def set_firmware_component(self, component):
        self._ColoredEncoderElement__on_led_brightness_changed.subject = component

    def reset(self):
        self._parameter_value_changed()

    def script_wants_forwarding(self):
        return super().script_wants_forwarding() or self._has_soft_connection

    def connect_to(self, parameter):
        self._has_soft_connection = False
        super().connect_to(parameter)

    def soft_connect_to(self, parameter):
        self._has_soft_connection = True
        self.mapped_object = parameter
        self._update_listeners_task.restart()

    def install_connections(self, *a, **k):
        if self._has_soft_connection:
            super().install_connections(nop, nop, a[-1])
        else:
            (super().install_connections)(*a, **k)

    def is_mapped_manually(self):
        return False

    def _parameter_value_changed(self):
        (r, g, b) = (0, 0, 0)
        parameter = self.mapped_object
        if liveobj_valid(parameter):
            parameter_value = clamp(normalized_parameter_value(parameter), self._minimum_parameter_value, 1.0)
            (r, g, b) = adjust_hsv_brightness(*self._base_led_color, *(parameter_value,))
        message = (self._send_message_generator)(*rgb_to_move(r, g, b))
        if message != self._last_sent_message:
            self.send_midi(message)
            self._last_sent_message = message

    def _update_parameter_listeners(self):
        parameter = self.mapped_object
        self._track = None
        if liveobj_valid(parameter):
            if parameter.name in DRY_WET_PARAMETER_NAMES:
                self._track = find_parent_track(parameter)
        self._ColoredEncoderElement__on_track_color_index_changed.subject = self._track
        self._ColoredEncoderElement__on_automation_state_changed.subject = parameter
        self._update_base_led_color()
        super()._update_parameter_listeners()

    def _update_base_led_color(self):
        parameter = self.mapped_object
        self._base_led_color = DEFAULT_LED_COLOR
        if liveobj_valid(parameter):
            if parameter.automation_state == 1:
                self._base_led_color = AUTOMATED_LED_COLOR
            elif liveobj_valid(self._track):
                if parameter.name in DRY_WET_PARAMETER_NAMES:
                    move_index = COLOR_INDEX_TO_MOVE_INDEX[self._track.color_index or 0]
                    self._base_led_color = hex_to_hsv(COLOR_TABLE[move_index][1])
        self._parameter_value_changed()

    @listens("automation_state")
    def __on_automation_state_changed(self):
        self._update_base_led_color()

    @listens("color_index")
    def __on_track_color_index_changed(self):
        self._update_base_led_color()

    @listens("led_brightness")
    def __on_led_brightness_changed(self, brightness):
        self._minimum_parameter_value = calculate_minimum_parameter_value(brightness)
        self._parameter_value_changed()
