from ...base import listenable_property, listens
from ..display import Renderable
from ..elements.touch import TouchElement
from . import ButtonControlBase, control_color

class ButtonControl(ButtonControlBase):

    class State(ButtonControlBase.State, Renderable):
        is_held = listenable_property.managed(False)
        color = control_color("DefaultButton.On")
        on_color = control_color(None)

        def __init__(self, color='DefaultButton.On', on_color=None, *a, **k):
            (super().__init__)(*a, **k)
            self.color = color
            self.on_color = on_color
            self._is_on = False

        @listenable_property
        def is_pressed(self):
            return self._is_pressed

        @property
        def is_on(self):
            return self._is_on

        @is_on.setter
        def is_on(self, is_on):
            if is_on != self._is_on:
                self._is_on = is_on
                self._send_current_color()

        def _send_button_color(self):
            if self.on_color is not None and self.is_on:
                self._control_element.set_light(self.on_color)
            elif self.color is not None:
                self._control_element.set_light(self.color)

        def _has_delayed_event(self):
            return True

        def _call_listener(self, listener_name, *a):
            (super()._call_listener)(listener_name, *a)
            if listener_name == "pressed":
                self.notify_is_pressed()
            elif listener_name == "pressed_delayed":
                self.is_held = True
            elif listener_name == "released":
                self.is_held = False
                self.notify_is_pressed()


class LockableButtonControl(ButtonControl):

    class State(ButtonControl.State):
        is_locked = listenable_property.managed(False)

        def set_control_element(self, control_element):
            super().set_control_element(control_element)
            self._State__on_is_locked_changed.subject = control_element
            self._update_is_locked()

        def _update_is_locked(self):
            self.is_locked = self._control_element is not None and self._control_element.is_locked

        @listens("is_locked")
        def __on_is_locked_changed(self, _):
            self._update_is_locked()


class TouchControl(ButtonControl):

    class State(ButtonControl.State):

        def set_control_element(self, control_element):
            super().set_control_element(control_element)
