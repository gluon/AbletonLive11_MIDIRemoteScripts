from .all import Notifications
from .meta import DefaultNotificationsMeta

class DefaultNotifications(Notifications, metaclass=DefaultNotificationsMeta):
    pass
