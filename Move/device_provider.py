from ableton.v3.control_surface import DeviceProvider as DeviceProviderBase
from ableton.v3.live import is_instrument_rack

class DeviceProvider(DeviceProviderBase):

    @staticmethod
    def can_skip_over_device_rack(device):
        return device.can_have_drum_pads or is_instrument_rack(device)
