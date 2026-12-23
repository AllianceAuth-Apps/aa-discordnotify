"""Tasks for Discord Notify."""

import random
from http import HTTPStatus

import grpc
from celery import shared_task
from discordproxy.exceptions import DiscordProxyGrpcError, DiscordProxyHttpError

from allianceauth.services.hooks import get_extension_logger
from app_utils.logging import LoggerAddTag

from . import __title__
from .core import forward_notification_to_discord

logger = LoggerAddTag(get_extension_logger(__name__), __title__)


@shared_task(bind=True)
def task_forward_notification_to_discord(  # noqa: PLR0917
    self,
    notification_id: int,
    discord_uid: int,
    title: str,
    message: str,
    level: str,
    timestamp: str,
):
    """Forward a notification to discord as task."""
    try:
        forward_notification_to_discord(
            notification_id=notification_id,
            discord_uid=discord_uid,
            title=title,
            message=message,
            level=level,
            timestamp=timestamp,
        )
    except DiscordProxyHttpError as exc:
        # users can block direct messages, which is not an error of this app
        if exc.status != HTTPStatus.FORBIDDEN:
            raise

        logger.warning(
            "Discord rejected notification %d for Discord user %d: %s",
            notification_id,
            discord_uid,
            exc,
        )
        return
    except DiscordProxyGrpcError as exc:
        # only retry on temporary problems, e.g. Discord Proxy is being restarted;
        # this can rarely send a message twice, which is better than losing it
        if exc.status not in {
            grpc.StatusCode.DEADLINE_EXCEEDED,
            grpc.StatusCode.UNAVAILABLE,
        }:
            raise

        countdown = 30 + int(random.uniform(0, 5) * 60)  # noqa: S311
        logger.warning(
            "Could not send notification %d to Discord: %s. "
            "Trying again in %d seconds.",
            notification_id,
            exc,
            countdown,
        )
        raise self.retry(countdown=countdown, exc=exc) from exc

    logger.info("Forwarded notification %d to Discord", notification_id)
