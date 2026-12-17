"""Challenge 1 · The connection to your observability service.

The shop calls only these three functions. It does not know which service you use.
Read the keys from environment variables (file .env). Never write a key in the code.
"""
from __future__ import annotations

from dotenv import load_dotenv
import os

from posthog import Posthog

load_dotenv()

# Write the name of your service, as `make draw` gives it. Example: "PostHog".
SERVICE = "PostHog"

posthog = Posthog(
    project_api_key=os.environ["OBSERVABILITY_KEY"],
    host=os.environ["OBSERVABILITY_HOST"],
)


def track(event: str, user_id: str, properties: dict) -> None:
    """Send one event of the user `user_id`, with its properties."""
    posthog.capture(event=event, user_id=user_id, properties=properties)

def capture_error(error: Exception, user_id: str, properties: dict) -> None:
    """Send one error (exception) that occurred during a request of the user `user_id`."""
    # TODO


def flush() -> None:
    """Make sure that all the events are sent. The programs call it before they stop."""
    # TODO
