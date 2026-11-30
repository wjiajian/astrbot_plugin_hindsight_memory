"""Minimal ``astrbot.api`` stand-in so helper modules import outside AstrBot.

Plugin modules log only through ``from astrbot.api import logger`` (marketplace
requirement), so tests that import them directly need this module present.
"""
import sys
import types


def install() -> None:
    astrbot = sys.modules.setdefault("astrbot", types.ModuleType("astrbot"))
    if not hasattr(astrbot, "__path__"):
        astrbot.__path__ = []
    api = sys.modules.setdefault("astrbot.api", types.ModuleType("astrbot.api"))
    if not hasattr(api, "logger"):
        api.logger = None
    astrbot.api = api


install()
