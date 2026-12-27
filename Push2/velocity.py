from ableton.v2.base import EventObject, liveobj_valid
from ableton.v2.control_surface import LiveObjectDecorator, get_parameter_by_name

class VelocityDeviceDecorator(LiveObjectDecorator, EventObject):

    def __init__(self, *a, **k):
        (super(VelocityDeviceDecorator, self).__init__)(*a, **k)
        self._add_switch_option(name="Operation",
          pname="Operation",
          labels=["Vel", "Rel", "Both"])
        self.register_disconnectables(self.options)
