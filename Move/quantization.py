from Live.Song import RecordingQuantization
from ableton.v3.base import listenable_property
from ableton.v3.control_surface.components import ClipActionsComponent
from ableton.v3.control_surface.controls import ButtonControl
from ableton.v3.live import liveobj_valid
from .step_sequence import GRID_RESOLUTIONS
QUANTIZATION_MAP = {resolution.step_length: (quantization, resolution.name) for resolution, quantization in zip(GRID_RESOLUTIONS, (
 RecordingQuantization.rec_q_eight_triplet,
 RecordingQuantization.rec_q_sixtenth,
 RecordingQuantization.rec_q_sixtenth_triplet,
 RecordingQuantization.rec_q_thirtysecond,
 "1/32t"))}

class QuantizationComponent(ClipActionsComponent):
    quantize_button = ButtonControl(color="ClipActions.Quantize",
      pressed_color="ClipActions.QuantizePressed")
    strength = listenable_property.managed(0.4)

    def __init__(self, preferences=None, grid_resolution=None, *a, **k):
        (super().__init__)(*a, name="Quantization", **k)
        self._get_settings = lambda: (
         QUANTIZATION_MAP[grid_resolution.step_length][0],
         self.strength)
        self._preferences = preferences if preferences is not None else {}
        self.strength = self._preferences.setdefault("quantization_strength", self.strength)
        self._did_quantize_pitch = False

    @property
    def index(self):
        return round(self.strength / 0.1) - 1

    @index.setter
    def index(self, index):
        self.strength = (index + 1) * 0.1
        self._preferences["quantization_strength"] = self.strength

    @quantize_button.pressed
    def quantize_button(self, _):
        self._did_quantize_pitch = False

    @quantize_button.released_immediately
    def quantize_button(self, _):
        if not self._did_quantize_pitch:
            self.quantize_clip()

    def quantize_clip(self):
        if self._do_quantize():
            self.notify(self.notifications.Clip.quantize, "Clip", int(self.strength * 100))

    def quantize_pitch(self, pitch, notification, pitch_name):
        if self.quantize_button.is_pressed:
            if self._do_quantize(pitch=pitch):
                self.notify(notification, pitch_name, int(self.strength * 100))
                self._did_quantize_pitch = True
                return True
        return False

    def _do_quantize(self, pitch=None):
        clip = self._target_track.target_clip
        if not liveobj_valid(clip):
            return False
        (resolution, strength) = self._get_settings()
        if isinstance(resolution, str):
            self.notify(self.notifications.Clip.error_quantize_invalid_resolution, resolution)
            return False
        if pitch is not None:
            clip.quantize_pitch(pitch, resolution, strength)
        else:
            clip.quantize(resolution, strength)
        return True
