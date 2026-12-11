# Copyright (c) 2017 Shotgun Software Inc.
#
# CONFIDENTIAL AND PROPRIETARY
#
# This work is provided "AS IS" and subject to the Shotgun Pipeline Toolkit
# Source Code License included in this distribution package. See LICENSE.
# By accessing, using, copying or modifying this work you indicate your
# agreement to the Shotgun Pipeline Toolkit Source Code License. All rights
# not expressly granted therein are reserved by Shotgun Software Inc.

import time

from sgtk.platform.qt import QtCore, QtGui


class Banner(QtGui.QLabel):
    """
    Banner that can be shown and then dismissed with an animation. Will always
    be shown for at least 3 seconds even if a request to hide it is done before
    the time is up. The banner will always be displayed at the top of the parent
    widget's window.

    Same banner as the one of the Loader app.
    """

    # Height of the widget.
    _HEIGHT = 32

    def __init__(self, parent):
        """
        :param parent: Parent widget.
        """
        super().__init__(parent)

        self.setStyleSheet(
            """
            background-color: {highlight};
            color: {text};
            border-bottom-left-radius: 10px;
            border-bottom-right-radius: 10px;
        """.format(
                highlight=self.palette().highlight().color().name(),
                text=self.palette().highlightedText().color().name(),
            )
        )

        self.hide()
        self._banner_animation = QtCore.QSequentialAnimationGroup(self)

        self._show_time = 0

    def hide_banner(self):
        """
        Hides the banner with a scrolling animation.
        """
        elapsed = (time.time() - self._show_time) * 1000

        # The animations are stored on the instance so they are not garbage
        # collected before the animation group is cleared.
        self._anim_pause = self._banner_animation.addPause(int(max(3000 - elapsed, 0)))

        expanded_pos = self._calc_expanded_pos()
        folded_pos = expanded_pos.translated(0, -self._HEIGHT)

        self._anim_sliding_out = QtCore.QPropertyAnimation(self, b"geometry")
        self._anim_sliding_out.setDuration(250)
        self._anim_sliding_out.setStartValue(expanded_pos)
        self._anim_sliding_out.setEndValue(folded_pos)
        self._banner_animation.addAnimation(self._anim_sliding_out)

        self._banner_animation.start()

    def show_banner(self, message):
        """
        Shows the banner at the top of the widget's dialog.

        :param message: Message to display in the banner.
        """
        # The widget is created in the app widget, which Toolkit then adds to a
        # dialog. The banner is displayed at the top of that dialog.
        if self.parentWidget() != self.window():
            self.setParent(self.window())

        self._banner_animation.clear()

        self.setGeometry(self._calc_expanded_pos())
        self.setText(message)
        self.show()
        self.raise_()

        # The banner remains visible at least 3 seconds.
        self._show_time = time.time()

    def _calc_expanded_pos(self):
        """
        Calculates the position of the banner in the parent window. The banner
        is centered and its top-side is flush with the dialog's top-side.

        :returns: The rectangle in which the banner will be displayed.
        :rtype: :class:`sgtk.platform.qt.QtCore.QRect`
        """
        window_size = self.window().size()
        banner_width = int(window_size.width() * 0.5)
        return QtCore.QRect(
            (window_size.width() - banner_width) // 2, 0, banner_width, self._HEIGHT
        )
