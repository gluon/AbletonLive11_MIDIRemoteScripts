from dataclasses import dataclass
from typing import Optional, Tuple
from ableton.v3.base import flatten
from ableton.v3.control_surface.display import DefaultNotifications, DisplaySpecification, view
from ableton.v3.control_surface.elements import adjust_string
from ableton.v3.live import liveobj_name
from .colors import Rgb, SimpleColor, make_color_for_liveobj
BLACK = Rgb.OFF.midi_value

@dataclass
class Content:
    header_color: SimpleColor
    lines: Tuple[(str, str, str)]
    parameters = None
    parameters: Optional[str]

    @classmethod
    def make_content(cls, state, *lines):
        knobs = list(flatten(state.elements.knobs))
        return cls(header_color=(make_color_for_liveobj(state.target_track.target_track)),
          lines=((
         liveobj_name(state.target_track.target_track),) + lines),
          parameters=("".join([adjust_string(knob.parameter_name or "-", 8) for knob in knobs] + [adjust_string(knob.parameter_value or "-", 8) for knob in knobs])))


class Notifications(DefaultNotifications):
    controlled_range = lambda _, text: (
     "Sends:", text)

    class Modes(DefaultNotifications):
        select = lambda comp, mode: (
         "{}:".format(comp.replace("_", " ")[:-1]),
         mode.title())


def create_root_view() -> view.View[Optional[Content]]:

    @view.View
    def main_view(state) -> Optional[Content]:
        return Content.make_content(state, liveobj_name(state.device.device) or "-", state.device.bank_name or "-")

    return view.CompoundView(view.DisconnectedView(), view.NotificationView(lambda state, notification: (Content.make_content)(state, *notification)), main_view)


def protocol(elements):

    def display(content: Content):
        if content:
            if content.lines:
                elements.display_config_element_1.send_value(content.header_color.midi_value)
                elements.display_config_element_2.send_value(BLACK)
                elements.display_config_element_3.send_value(BLACK)
                elements.display_line_1.display_message(content.lines[0])
                elements.display_line_2.display_message(content.lines[1])
                elements.display_line_3.display_message(content.lines[2])
            if content.parameters:
                elements.parameter_display.display_message(content.parameters)

    return display


display_specification = DisplaySpecification(create_root_view=create_root_view,
  protocol=protocol,
  notifications=Notifications)
