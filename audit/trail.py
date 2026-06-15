import logging

from shared.serial import to_log_dict

logger = logging.getLogger("audit")


def record_change(entity, action):
    logger.info("audit action=%s entity=%s", action, to_log_dict(entity))
