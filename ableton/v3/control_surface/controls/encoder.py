from ableton.v2.control_surface.control import StepEncoderControl as StepEncoderControlBase
from ..display import Renderable

class StepEncoderControl(StepEncoderControlBase):

    class State(StepEncoderControlBase.State, Renderable):
        pass
