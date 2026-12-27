

class DetailViewController:

    def __init__(self, application, show_clip=True, *a, **k):
        (super().__init__)(*a, **k)
        self._did_show = False
        self._app_view = application.view
        self._detail_was_visible = False
        self._sub_view_was_visible = False
        self._sub_view_name = "Detail/{}".format("Clip" if show_clip else "DeviceChain")

    def show(self):
        self._detail_was_visible = self._app_view.is_view_visible("Detail")
        self._sub_view_was_visible = self._app_view.is_view_visible(self._sub_view_name, False)
        if not self._sub_view_was_visible:
            self._app_view.show_view(self._sub_view_name)
        self._did_show = True

    def restore(self):
        if self._did_show:
            if not self._detail_was_visible:
                self._app_view.hide_view("Detail")
            elif not self._sub_view_was_visible:
                self._app_view.hide_view(self._sub_view_name)
        self._did_show = False
