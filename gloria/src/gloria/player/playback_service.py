"""Keeps audio playing in the background and shows the media notification.

Android creates this service itself, so it finds the session through the
module variable below instead of getting it passed in.
"""

from androidx.media3.session import MediaSession, MediaSessionService
from java import Override, constructor, jvoid, static_proxy

SERVICE_CLASS = "gloria.player.playback_service.PlaybackService"

current_session: MediaSession | None = None


def share_session(session: MediaSession) -> None:
    global current_session
    current_session = session


class PlaybackService(static_proxy(MediaSessionService)):
    @constructor([])
    def __init__(self) -> None:
        super().__init__()

    @Override(jvoid, [])
    def onCreate(self) -> None:
        MediaSessionService.onCreate(self)
        if current_session is None:
            self.stopSelf()
        else:
            self.addSession(current_session)

    @Override(MediaSession, [MediaSession.ControllerInfo])
    def onGetSession(self, controller: MediaSession.ControllerInfo) -> MediaSession:
        return current_session
