from Launchkey_MK4.elements import LaunchkeyCommonElements

class Elements(LaunchkeyCommonElements):

    def __init__(self, *a, **k):
        (super().__init__)(*a, **k)
        self.add_mono_button(102, "Track_Left_Button")
        self.add_mono_button(103, "Track_Right_Button")
        self.add_shifted_control(self.record_button)
