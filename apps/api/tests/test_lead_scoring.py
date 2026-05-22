from app.services.lead_scoring import compute_lead_score


def test_compute_lead_score_prefers_stronger_signals() -> None:
    score = compute_lead_score(
        activity_score=8.0,
        buying_signals=[
            {"type": "hiring", "strength": 0.9},
            {"type": "operations", "strength": 0.8},
        ],
        relevance_score=0.85,
        company_size="11-50",
    )
    assert score.total > 0.7

