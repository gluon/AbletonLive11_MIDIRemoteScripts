from ableton.v3.control_surface import InternalParameter
from ableton.v3.control_surface.controls import StepEncoderControl
from ableton.v3.live import liveobj_valid

def register_internal_parameter(parent, name, display_fn):
    return parent.register_disconnectable(InternalParameter(name=name, display_value_conversion=display_fn))


class InternalParameterControl(StepEncoderControl):

    class State(StepEncoderControl.State):

        def __init__(self, num_steps=64, *a, **k):
            (super().__init__)(*a, num_steps=num_steps, **k)
            self._parameter = None

        @property
        def parameter(self):
            return self._parameter

        @parameter.setter
        def parameter(self, parameter):
            self._parameter = parameter

        def set_control_element(self, control_element):
            if self._control_element:
                self._control_element.release_parameter()
            super().set_control_element(control_element)
            if self._control_element:
                if liveobj_valid(self._parameter):
                    self._control_element.connect_to(self._parameter)
