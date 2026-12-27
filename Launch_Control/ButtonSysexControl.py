from _Framework.SysexValueControl import SysexValueControl as SysexValueControl

class ButtonSysexControl(SysexValueControl):

    def set_light(self, value):
        pass

    def is_momentary(self):
        return False
