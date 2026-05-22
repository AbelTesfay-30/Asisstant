from dataclasses import dataclass

from app.db.models import ServiceOffering


@dataclass(slots=True)
class MatchResult:
    service_slug: str
    service_name: str
    score: float
    rationale: str
    pain_points: list[str]


def match_services(
    *,
    offerings: list[ServiceOffering],
    industry: str | None,
    role_title: str,
    detected_pain_points: list[str],
) -> list[MatchResult]:
    results: list[MatchResult] = []
    normalized_industry = (industry or "").lower()
    role = role_title.lower()
    for offering in offerings:
        icp_industries = [value.lower() for value in offering.ideal_customer_profile.get("industries", [])]
        industry_match = 0.25 if normalized_industry in icp_industries else 0.05
        role_match = 0.2 if any(token in role for token in ["founder", "head", "director", "recruit"]) else 0.08
        pain_overlap = len(set(item.lower() for item in detected_pain_points) & set(p.lower() for p in offering.pain_points))
        pain_score = min(0.45, pain_overlap * 0.15)
        score = round(min(1.0, industry_match + role_match + pain_score + 0.15), 3)
        rationale = (
            f"{offering.name} aligns because the lead shows {', '.join(detected_pain_points[:2]) or 'operational pain'} "
            f"and operates in a segment compatible with {', '.join(icp_industries) or 'broad AI services'}."
        )
        results.append(
            MatchResult(
                service_slug=offering.slug,
                service_name=offering.name,
                score=score,
                rationale=rationale,
                pain_points=offering.pain_points,
            )
        )
    results.sort(key=lambda item: item.score, reverse=True)
    return results

