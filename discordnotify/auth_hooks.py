"""Hooks for integrating Discord Notify into Alliance Auth."""

from allianceauth import hooks
from allianceauth.services.hooks import UrlHook

from . import urls


@hooks.register("url_hook")
def register_urls():
    """Register the URLs of this app."""
    return UrlHook(urls, "discordnotify", r"^discordnotify/")
