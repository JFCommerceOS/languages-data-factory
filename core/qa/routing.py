def route_segment(score: float, approve_threshold: float, review_threshold: float) -> str:
    if score >= approve_threshold:
        return "auto_approved"
    if score >= review_threshold:
        return "needs_review"
    return "rejected"
