from typing import cast
from ableton.v3.base import depends
from ableton.v3.control_surface.components import SessionNavigationComponent as SessionNavigationComponentBase
from ableton.v3.control_surface.display import Renderable
from ableton.v3.live import action

class SessionNavigationComponent(SessionNavigationComponentBase, Renderable):

    @depends(session_ring=None)
    def __init__(self, session_ring=None, *a, **k):
        (super().__init__)(*a, session_ring=session_ring, **k)
        self._session_ring = session_ring
        self.register_slot(self._page_horizontal.scrollable, self._on_tracks_scrolled, "scrolled")

    def _on_tracks_scrolled(self):
        if self._session_ring.track_offset in range(len(self.song.tracks)):
            if action.select(self.song.tracks[self._session_ring.track_offset]):
                self.notify(self.notifications.Track.select, cast(str, self.song.view.selected_track.name))
