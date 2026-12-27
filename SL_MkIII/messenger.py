from ableton.v2.base import const, nop
from ableton.v2.base.dependency import dependency as dependency

class Messenger:
    message = dependency(message=(const(nop)))
