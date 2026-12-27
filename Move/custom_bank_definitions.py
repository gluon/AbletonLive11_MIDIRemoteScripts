from copy import deepcopy
from ableton.v2.base.collection import IndexedDict
from ableton.v3.control_surface import BANK_DEFINITIONS, BANK_MAIN_KEY, BANK_PARAMETERS_KEY
from ableton.v3.live import liveobj_valid
from .banking_util import use
SHIFTED_PARAMETER_MAPPINGS = {'DrumCell':('Detune', 'Length'), 
 'OriginalSimpler':('Detune', 'L Rate', 'L Sync Rate', 'S Length')}

def is_shifted_parameter_mapping(device_name, parameter):
    return liveobj_valid(parameter) and parameter.original_name in SHIFTED_PARAMETER_MAPPINGS.get(device_name, ())


CUSTOM_BANK_DEFINITIONS = deepcopy(BANK_DEFINITIONS)
CUSTOM_BANK_DEFINITIONS["ChannelEq"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         "Low Gain",
                         "Mid Gain",
                         use("Mid Freq").with_name("Mid Frequency"),
                         "High Gain",
                         use("Highpass On").with_name("High-Pass"),
                         use("Gain").with_name("Output"),
                         "",
                         "")}),))
CUSTOM_BANK_DEFINITIONS["Chorus2"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         "Mode",
                         "Rate",
                         "Amount",
                         use("Shape").if_parameter("Mode").has_value("Vibrato").else_use("Feedback"),
                         use("HPF Freq").with_name("High-Pass Freq"),
                         use("").if_parameter("Mode").has_value("Vibrato").else_use("Width"),
                         "Warmth",
                         "Dry/Wet")}),))
CUSTOM_BANK_DEFINITIONS["Delay"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         use("L 16th").with_name("Time in 16ths").if_parameter("L Sync").has_value("On").else_use("L Time").with_name("Time"),
                         "Feedback",
                         use("Filter Freq").with_name("Filter Frequency"),
                         "Filter Width",
                         use("Mod Freq").with_name("Modulation Freq"),
                         use("Filter < Mod").with_name("Filter Modulation"),
                         use("Dly < Mod").with_name("Time Modulation"),
                         "Dry/Wet")}),))
CUSTOM_BANK_DEFINITIONS["Drift"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: ('Osc 1 Wave', 'Osc 1 Shape', 'Osc 1 Gain', 'Osc 2 Gain', 'LP Freq', 'LP Reso', 'Env 1 Attack',
 'Env 1 Release')}),))
CUSTOM_BANK_DEFINITIONS["DrumCell"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         use("Transpose").if_shift(False).else_use("Detune"),
                         "Start",
                         "Attack",
                         "Hold",
                         use("Decay").if_shift(False).else_use("Length"),
                         use("FX Type").with_name("Playback Effect"),
                         use("Pitch Env Amt").with_name("Pitch Env Amount").if_parameter("FX Type").has_value("Pitch Env").else_use("Sub Amt").with_name("Sub Amount").if_parameter("FX Type").has_value("Sub Osc").else_use("Noise Amt").with_name("Noise Amount").if_parameter("FX Type").has_value("Noise").else_use("Loop Offset").if_parameter("FX Type").has_value("Loop").else_use("Stretch Factor").if_parameter("FX Type").has_value("Stretch").else_use("Punch Amt").with_name("Punch Amount").if_parameter("FX Type").has_value("Punch").else_use("8-Bit Rate").if_parameter("FX Type").has_value("8-Bit").else_use("FM Amt").with_name("FM Amount").if_parameter("FX Type").has_value("FM").else_use("RM Amt").with_name("Ring Mod Amt"),
                         use("Pitch Env Decay").if_parameter("FX Type").has_value("Pitch Env").else_use("Sub Freq").with_name("Sub Frequency").if_parameter("FX Type").has_value("Sub Osc").else_use("Noise Color").with_name("Noise Frequency").if_parameter("FX Type").has_value("Noise").else_use("Loop Length").if_parameter("FX Type").has_value("Loop").else_use("Grain Size").if_parameter("FX Type").has_value("Stretch").else_use("Punch Release").if_parameter("FX Type").has_value("Punch").else_use("8-Bit Flt Decay").with_name("8-Bit Decay").if_parameter("FX Type").has_value("8-Bit").else_use("FM Freq").with_name("FM Frequency").if_parameter("FX Type").has_value("FM").else_use("RM Freq").with_name("Ring Mod Freq"))}),))
CUSTOM_BANK_DEFINITIONS["PhaserNew"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         "Mode",
                         use("Mod Rate").with_name("Rate").if_parameter("Mod Sync").has_value("On").else_use("Mod Freq").with_name("Frequency"),
                         "Amount",
                         "Feedback",
                         use("Center Freq").if_parameter("Mode").has_value("Phaser").else_use("Flange Time").if_parameter("Mode").has_value("Flanger").else_use("Doubler Time").if_parameter("Mode").has_value("Doubler"),
                         "Notches",
                         "Warmth",
                         "Dry/Wet")}),))
CUSTOM_BANK_DEFINITIONS["Redux2"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         "Sample Rate",
                         "Jitter",
                         "Bit Depth",
                         use("Quantizer Shape").with_name("Shape"),
                         use("Pre-Filter On").with_name("Pre-Filter"),
                         use("Post-Filter On").with_name("Post-Filter"),
                         use("Post-Filter").with_name("Post-Filter Freq"),
                         "Dry/Wet")}),))
CUSTOM_BANK_DEFINITIONS["Reverb"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         "Decay Time",
                         "Room Size",
                         "In Filter Freq",
                         "Predelay",
                         "Stereo Image",
                         use("LowShelf Gain").with_name("Lo Shelf Gain"),
                         use("HiFilter Freq").with_name("Hi Filter Freq").if_parameter("HiFilter Type").has_value("Lowpass").else_use("HiShelf Gain").with_name("Hi Shelf Gain"),
                         "Dry/Wet")}),))
CUSTOM_BANK_DEFINITIONS["Saturator"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         "Drive",
                         "Type",
                         use("Base").with_name("Color Low"),
                         use("Frequency").with_name("Color Frequency"),
                         use("Width").with_name("Color Width"),
                         use("Depth").with_name("Color High"),
                         "Output",
                         "Dry/Wet")}),))
CUSTOM_BANK_DEFINITIONS["OriginalSimpler"] = IndexedDict((
 (
  BANK_MAIN_KEY,
  {BANK_PARAMETERS_KEY: (
                         use("Transpose").if_shift(False).else_use("Detune"),
                         use("Ve Attack").with_name("Attack").if_parameter("Multi Sample").has_value("On").else_use("Start").if_parameter("Mode").does_not_have_value("Slicing").else_use("Sensitivity").if_parameter("Slice by").has_value("Transient").else_use("Division").if_parameter("Slice by").has_value("Beat").else_use("Regions").if_parameter("Slice by").has_value("Region").else_use(""),
                         use("Nudge").if_parameter("Mode").has_value("Slicing").else_use("Ve Decay").with_name("Decay").if_parameter("Multi Sample").has_value("On").else_use("Ve Attack").with_name("Attack").if_parameter("Mode").has_value("Classic").else_use("End"),
                         use("Ve Sustain").with_name("Sustain").if_parameter("Multi Sample").has_value("On").else_use("Ve Decay").with_name("Decay").if_parameter("Mode").has_value("Classic").else_use("Fade In"),
                         use("S Length").with_name("Playback Length").if_shift(True).and_parameter("Mode").has_value("Classic").else_use("Ve Release").with_name("Release").if_parameter("Multi Sample").has_value("On").or_parameter("Mode").has_value("Classic").else_use("Fade Out"),
                         use("Filter Freq").with_name("Filter Frequency"),
                         use("Filter Res").with_name("Filter Resonance"),
                         use("Filt < LFO").with_name("Filter LFO").if_shift(False).else_use("L Rate").with_name("LFO Rate").if_parameter("L Sync").has_value("Free").else_use("L Sync Rate").with_name("LFO Rate"))}),))
