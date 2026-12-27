from functools import partial
from ableton.v3.control_surface import MIDI_NOTE_TYPE, ElementsBase, MapMode
from . import midi
CONTINUOUS_PARAMETER_SENSITIVITY = 0.3

class Elements(ElementsBase):

    def __init__(self, *a, **k):
        (super().__init__)(*a, **k)
        self.add_modifier_button(17, "Shift_Button")
        self.add_button(13, "Encoder_Push_Button")
        self.add_button(18, "Main_Mode_Button", is_private=True)
        self.add_button(32, "Shifted_Pad_0")
        self.add_button(73, "Undo_Button", is_momentary=False)
        self.add_button(74, "Loop_Button", is_momentary=False)
        self.add_button(76, "Play_Button", is_momentary=False)
        self.add_button(77, "Record_Button", is_momentary=False)
        self.add_button(78, "Overdub_Button", is_momentary=False)
        self.add_button(80, "Minus_Button")
        self.add_button(81, "Plus_Button")
        self.add_button(82, "Tap_Tempo_Button")
        self.add_button_matrix([
         [
          48, 49, 50, 51], [44, 45, 46, 47], [40, 41, 42, 43], [36, 37, 38, 39]],
          "Pads",
          msg_type=MIDI_NOTE_TYPE,
          channels=9,
          led_channel=(midi.FULL_BRIGHTNESS_LED_CHANNEL),
          is_rgb=True)
        self.add_submatrix((self.pads), "Pad_Bank_A_Row_0", rows=(0, 1))
        self.add_submatrix((self.pads), "Pad_Bank_A_Row_1", rows=(1, 2))
        self.add_submatrix((self.pads), "Pad_Bank_B_Row_0", rows=(2, 3))
        self.add_submatrix((self.pads), "Pad_Bank_B_Row_1", rows=(3, 4))
        self.add_modified_control(control=(self.encoder_push_button),
          modifier=(self.shift_button))
        self.add_modified_control(control=(self.tap_tempo_button),
          modifier=(self.shift_button))
        self.add_modified_control(control=(self.undo_button), modifier=(self.shift_button))
        self.add_modified_control(control=(self.play_button), modifier=(self.shift_button))
        self.add_modified_control(control=(self.record_button), modifier=(self.shift_button))
        self.add_modified_control(control=(self.overdub_button), modifier=(self.shift_button))
        self.add_modified_control(control=(self.minus_button), modifier=(self.shift_button))
        self.add_modified_control(control=(self.plus_button), modifier=(self.shift_button))
        self.add_encoder(14, "Encoder", map_mode=(MapMode.LinearTwoCompliment))
        self.add_modified_control(control=(self.encoder), modifier=(self.shift_button))
        self.add_encoder_matrix([
         range(24, 28), range(28, 32)],
          "Knobs",
          map_mode=(MapMode.AccelTwoCompliment),
          mapping_sensitivity=CONTINUOUS_PARAMETER_SENSITIVITY)
        self.add_submatrix(self.knobs, "Send_Knobs", (1, 4))
        self.add_sysex_element((midi.make_message(midi.PAD_MODE_MESSAGE_ID, 0)[:-2]),
          "Pad_Mode_Element",
          use_first_byte_as_value=True)
        self.add_sysex_element(midi.SYSEX_HEADER + (midi.MAIN_MODE_MESSAGE_ID,), "Main_Mode_Element")
        self.add_sysex_element(midi.SYSEX_HEADER + (midi.FIRMWARE_COMMANDS_MESSAGE_ID,), "Firmware_Commands_Element")

        def generate_display_message(line_index, text):
            return (midi.make_message)(midi.MAIN_DISPLAY_MESSAGE_ID, 2, line_index, *text + (0, ))

        def generate_config_message(line_index, *config):
            return (midi.make_message)(midi.DISPLAY_CONFIG_MESSAGE_ID, line_index, *config)

        for i in range(3):
            self.add_sysex_display_line(midi.make_message(midi.MAIN_DISPLAY_MESSAGE_ID, i)[:-1], "Display_Line_{}".format(i + 1), partial(generate_display_message, i))
            self.add_sysex_element((midi.make_message(midi.DISPLAY_CONFIG_MESSAGE_ID, i)[:-1]),
              ("Display_Config_Element_{}".format(i + 1)),
              (partial(generate_config_message, i)),
              optimized=True)

        self.add_sysex_display_line((midi.make_message(midi.PARAMETER_DISPLAY_MESSAGE_ID, 0)),
          "Parameter_Display",
          (lambda text: (midi.make_message)(midi.PARAMETER_DISPLAY_MESSAGE_ID, *text)),
          is_private=True)
        self.parameter_display.is_private = True
        self.add_sysex_element(midi.make_message(midi.DISPLAY_STATUS_QUERY_MESSAGE_ID, 0)[:-4], "Display_Status_Query_Element")
        self.add_sysex_element(midi.make_message(midi.DISPLAY_STATUS_REPLY_MESSAGE_ID, 0)[:-2], "Display_Status_Reply_Element", lambda *value: (midi.make_message)(midi.DISPLAY_STATUS_REPLY_MESSAGE_ID, *value))
