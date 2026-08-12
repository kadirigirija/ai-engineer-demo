from datetime import datetime, timezone, timedelta


def is_fresh(date_string):

    try:

        published = datetime.fromisoformat(
            date_string.replace("Z", "+00:00")
        )

        now = datetime.now(timezone.utc)

        age = now - published

        return timedelta(0) <= age <= timedelta(hours=24)

    except Exception:

        return False