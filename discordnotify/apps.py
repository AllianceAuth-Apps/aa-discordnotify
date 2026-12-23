"""App configuration for Discord Notify."""

from django.apps import AppConfig


class DiscordnotifyConfig(AppConfig):
    """Configuration for the Discord Notify app."""

    name = "discordnotify"
    label = "discordnotify"
    verbose_name = "discordnotify"

    def ready(self):
        """Connect the signal handlers."""
        from . import signals  # noqa: F401
