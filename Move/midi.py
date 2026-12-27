from enum import IntEnum
from typing import NamedTuple, Optional
from ableton.v3.control_surface.midi import SYSEX_END, SYSEX_START
MANUFACTURER_ID = (0, 33, 29)
SYSEX_HEADER = (
 SYSEX_START,) + MANUFACTURER_ID + (1, 1)
IDENTITY_RESPONSE_LENGTH = 23
ENCODER_LED_HEADER = SYSEX_HEADER + (59, 16)
NOTE_MODE_FEEDBACK_CHANNELS = list(range(9, 16))

class ControlMode(IntEnum):
    control_surface = 0
    standalone = 1


def make_message(command_id, arguments=tuple()):
    return SYSEX_HEADER + (command_id,) + arguments + (SYSEX_END,)


def make_set_led_brightness_message(brightness):
    return make_message(6, (brightness,))


def make_get_led_brightness_message():
    return make_message(7)


def make_wake_up_display_message():
    return make_message(8, (127, 127))


def make_set_poly_aftertouch_mode():
    return make_message(30, (1, ))


def make_shut_down_message():
    return make_message(57, (6, ))


def make_clear_power_button_event_message():
    return make_message(57, (2, ))


def make_power_state_message():
    return make_message(58)


def make_shut_down_image_message():
    return make_message(65, (1, 0))


def make_set_control_mode_message(mode_id=ControlMode.standalone):
    return make_message(70, (mode_id,))


def make_get_control_mode_message():
    return make_message(71)


def bit_is_set(byte, bit_mask):
    return byte & bit_mask != 0


def from_7L7M(lsb, msb):
    return lsb + (msb << 7)


def from_7L7777M(data):
    return data[0] + (data[1] << 7) + (data[2] << 14) + (data[3] << 21) + (data[4] << 28)


class FirmwareDetails(NamedTuple):
    major: int
    minor: int
    build: int
    serial = 0
    serial: Optional[int]
    board_revision = 0
    board_revision: Optional[int]

    @staticmethod
    def from_bytes(data):
        if len(data) != IDENTITY_RESPONSE_LENGTH:
            return
        return FirmwareDetails(major=(data[10]),
          minor=(data[11]),
          build=(from_7L7M(data[12], data[13])),
          serial=(from_7L7777M(data[14:19])),
          board_revision=(data[19]))

    def to_strings(self):
        return (
         "XMOS {}.{} Build {}".format(self.major, self.minor, self.build),
         "Serial Number {}".format(self.serial),
         "Board Revision {}".format(self.board_revision))
