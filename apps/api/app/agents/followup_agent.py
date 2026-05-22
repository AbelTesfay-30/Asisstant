from datetime import datetime, timedelta, timezone

from app.core.config import get_settings
from app.db.models import Lead


class FollowUpAgent:
    def suggest(self, lead: Lead) -> tuple[datetime, str]:
        settings = get_settings()
        due_at = (lead.last_contacted_at or datetime.now(timezone.utc)) + timedelta(
            hours=settings.min_hours_between_touches
        )
        reason = "Lead has not progressed and is ready for a low-pressure follow-up."
        return due_at, reason

