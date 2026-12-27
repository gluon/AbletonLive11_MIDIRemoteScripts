from ableton.v3.base import EventObject, clamp
from .menu import MenuItem

class MenuCursor(EventObject):
    __events__ = ('content', )

    def __init__(self, *a, **k):
        (super().__init__)(*a, **k)
        self._menu = None
        self._current_item = None

    @property
    def menu(self):
        return self._menu

    @menu.setter
    def menu(self, menu):
        self._menu = menu
        self._current_item = menu
        if menu:
            menu.index = 0
        self.notify_content()

    @property
    def position(self):
        num_items = len(self._current_item.visible_items)
        if self._current_item.index == 0:
            return 0
        if num_items > 2:
            if self._current_item.index == num_items - 1:
                return 2
        return 1

    @position.setter
    def position(self, delta):
        visible_items = self._current_item.visible_items
        if visible_items:
            new_index = clamp(self._current_item.index + delta, 0, len(visible_items) - 1)
            if self._current_item.index != new_index:
                self._current_item.index = new_index
                if isinstance(self._current_item, MenuItem):
                    self._current_item.property_setter(new_index)
                self.notify_content()

    def can_go_back(self):
        return self._current_item and isinstance(self._current_item, MenuItem)

    def go_back(self, to_top=False):
        if to_top:
            self._menu.index = 0
        self._current_item = self._menu
        self.notify_content()

    def click(self):
        item = self._current_item.visible_items[self._current_item.index]
        if item.click_action:
            item.click_action()
        else:
            if item.visible_items:
                self._current_item = item
            else:
                self.go_back()
        self.notify_content()

    def get_content(self):
        return self._current_item.content_fn(self._current_item, self.position)
