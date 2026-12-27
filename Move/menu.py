from dataclasses import dataclass
from typing import Callable, List, Optional
from ableton.v3.base import PITCH_NAMES, depends, nop
from .display_util import MAX_LINES, Content, HorizontalListContent, VerticalListContent
from .melodic_pattern import SCALES
from .quantization import QUANTIZATION_MAP
from .step_sequence import DEFAULT_GRID_RESOLUTION_INDEX

def list_content(menu, list_index):
    visible_items = menu.visible_items
    start = menu.index
    start = max(0, start - 1 if start < len(visible_items) - 1 else start - 2)
    items = menu.items[start:max(start + MAX_LINES, start + 2)]
    return VerticalListContent(lines=[str(item.name_transform() or item.name) for item in items],
      list_index=list_index,
      list_cursor_char=(visible_items[menu.index].cursor_char if visible_items else ""))


def simple_content(menu_item, _):
    return HorizontalListContent(lines=[
     menu_item.name, menu_item.items[menu_item.index].name])


@depends(firmware=None)
def create_settings_menu(component, firmware=None):
    menu = Menu(items=[
     MenuItem(name_transform=(lambda: "Battery {}%".format(firmware.battery_level)),
       items=[
      MenuItem()],
       content_fn=(lambda *_: Content(lines=[
      "{}\nBattery {}%".format(firmware.charging_state, firmware.battery_level)]))),
     MenuItem(name="Standalone", click_action=(firmware.switch_to_standalone)),
     MenuItem(name="Brightness",
       name_transform=(lambda: "Brightness {}".format(firmware.led_brightness.name.title())),
       items=[
      None],
       property_setter=(firmware.set_led_brightness_index),
       content_fn=simple_content)])

    def rebuild_led_brightness_menu(_):
        menu.items[2].items = [MenuItem(name=(led.name.title())) for led in firmware.led_brightness_values]

    def update(_):
        menu.items[2].index = list(firmware.led_brightness_values).index(firmware.led_brightness)
        component.update_menu(menu)

    for event in ('battery_level', 'charging_state', 'led_brightness'):
        component.register_slot(firmware, update, event)

    component.register_slot(firmware, rebuild_led_brightness_menu, "led_brightness_values")
    rebuild_led_brightness_menu(menu)
    return menu


@depends(song=None, note_layout=None)
def create_scale_menu(component, song=None, note_layout=None):
    menu = Menu(items=[
     MenuItem(name_transform=(lambda: "In-Key" if note_layout.is_in_key else "Chromatic"),
       click_action=(note_layout.toggle_is_in_key)),
     MenuItem(name_transform=(lambda: PITCH_NAMES[song.root_note]),
       items=[MenuItem(name=p) for p in PITCH_NAMES],
       index=(note_layout.root_note),
       property_setter=(lambda x: setattr(note_layout, "root_note", x))),
     MenuItem(name_transform=(lambda: song.scale_name),
       items=[MenuItem(name=(s.name)) for s in SCALES],
       index=(SCALES.index(note_layout.scale)),
       property_setter=(lambda x: setattr(note_layout, "scale", SCALES[x]))),
     MenuItem(name_transform=(lambda: note_layout.interval_name),
       click_action=(note_layout.toggle_interval))])

    def update(_):
        menu.items[1].index = note_layout.root_note
        menu.items[2].index = SCALES.index(note_layout.scale)
        menu.items[3].hidden = not note_layout.is_in_key
        component.update_menu(menu)

    component.register_slot(note_layout, update, "is_in_key")
    component.register_slot(note_layout, update, "root_note")
    component.register_slot(note_layout, update, "scale")
    return menu


@depends(song=None, quantization=None, grid_resolution=None)
def create_workflow_menu(component, song=None, quantization=None, grid_resolution=None):
    menu = Menu(items=[
     MenuItem(name="Quantize",
       name_transform=(lambda: "Quantize {}%".format(int(quantization.strength * 100))),
       items=[MenuItem(name=("{}%".format(i * 10))) for i in range(1, 11)],
       property_setter=(lambda x: setattr(quantization, "index", x)),
       content_fn=simple_content,
       index=(quantization.index)),
     MenuItem(name="Step Grid",
       name_transform=(lambda: "Step Grid {}".format(QUANTIZATION_MAP[grid_resolution.step_length][1])),
       items=[MenuItem(name=(s[1])) for s in QUANTIZATION_MAP.values()],
       property_setter=(lambda x: setattr(grid_resolution, "index", x)),
       content_fn=simple_content,
       index=DEFAULT_GRID_RESOLUTION_INDEX),
     MenuItem(name_transform=(lambda: "Autmtn. Arm {}".format("On" if song.session_automation_record else "Off")),
       click_action=(lambda: setattr(song, "session_automation_record", not song.session_automation_record)))])
    component.register_slot(song, lambda: component.update_menu(menu), "session_automation_record")
    return menu


@dataclass
class Menu:
    items = None
    items: List
    index = 0
    index: int
    content_fn = list_content
    content_fn: Callable

    @property
    def visible_items(self) -> List:
        if self.items:
            return list(filter((lambda i: not i.hidden), self.items))
        return []


@dataclass
class MenuItem(Menu):
    name = None
    name: Optional[str]
    name_transform = nop
    name_transform: Optional[Callable]
    cursor_char = "-"
    cursor_char: Optional[str]
    click_action = None
    click_action: Optional[Callable]
    property_setter = None
    property_setter: Optional[Callable]
    hidden = False
    hidden: Optional[bool]

    def __post_init__(self):
        if self.items:
            self.cursor_char = ">"
