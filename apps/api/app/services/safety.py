from datetime import datetime, timedelta, timezone

from app.core.config import get_settings
from app.db.models import Lead


settings = get_settings()


def can_schedule_touch(lead: Lead) -> tuple[bool, str]:
    if settings.message_mode != "draft_only":
        return False, "Outbound sending is disabled. Only draft generation is allowed."
    if lead.last_contacted_at is None:
        return True, "No prior touch recorded."
    cooldown = timedelta(hours=settings.min_hours_between_touches)
    allowed_at = lead.last_contacted_at + cooldown
    if datetime.now(timezone.utc) < allowed_at:
        return False, f"Follow-up too soon. Wait until {allowed_at.isoformat()}."
    return True, "Touch cadence is within safe limits."

