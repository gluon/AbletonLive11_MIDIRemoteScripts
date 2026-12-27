from ableton.v3.control_surface.components import AutoArmComponent as AutoArmComponentBase
from ableton.v3.control_surface.components.auto_arm import track_can_be_auto_armed

class AutoArmComponent(AutoArmComponentBase):

    def restore_auto_arm(self):
        if self.application.number_of_push_apps_running == 0:
            if self.needs_restore_auto_arm:
                song = self.song
                exclusive_arm = song.exclusive_arm
                for track in song.tracks:
                    if exclusive_arm or track_can_be_auto_armed(track):
                        if track.can_be_armed:
                            track.arm = False
