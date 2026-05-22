from types import SimpleNamespace

from app.services.matching import match_services


def test_match_services_returns_ranked_services() -> None:
    offerings = [
        SimpleNamespace(
            slug="recruitment-automation",
            name="AI Recruitment Automation",
            ideal_customer_profile={"industries": ["hr tech"]},
            pain_points=["manual candidate screening", "high recruiter load"],
        ),
        SimpleNamespace(
            slug="mvp-development",
            name="Startup MVP Engineering",
            ideal_customer_profile={"industries": ["startup"]},
            pain_points=["need to ship fast"],
        ),
    ]
    results = match_services(
        offerings=offerings,  # type: ignore[arg-type]
        industry="HR Tech",
        role_title="Founder",
        detected_pain_points=["manual candidate screening"],
    )
    assert results[0].service_slug == "recruitment-automation"

