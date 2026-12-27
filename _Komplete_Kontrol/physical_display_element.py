from itertools import chain
from ableton.v2.control_surface.elements import PhysicalDisplayElement as PhysicalDisplayElementBase

class PhysicalDisplayElement(PhysicalDisplayElementBase):

    def _build_display_message(self, display):
        return chain(*map((lambda x: self._translate_string(str(x).strip())), display._logical_segments))

    def _request_send_message(self):
        self._send_message()
