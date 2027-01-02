
from sqlalchemy.orm import Session

from app.models.security_scan import SecurityScan


def save_security_scan(
    db: Session,
    user_id,
    scan_type: str,
    scanned_content: str,
    result: dict
):
    if scan_type == "url":
        malicious_probability = result.get("malicious_probability")
        benign_probability = result.get("benign_probability")
    else:
        malicious_probability = result.get("spam_probability")
        benign_probability = result.get("ham_probability")

    scan = SecurityScan(
        user_id=user_id,
        scan_type=scan_type,
        scanned_content=scanned_content,
        prediction=result["prediction"],
        risk_level=result["risk_level"],
        malicious_probability=malicious_probability,
        benign_probability=benign_probability,
        reasons=result["reasons"],
        recommendation=result["recommendation"]
    )

    db.add(scan)
    db.commit()
    db.refresh(scan)

    return scan


def get_security_scan_history(
    db: Session,
    user_id,
    scan_type: str | None = None,
    skip: int = 0,
    limit: int = 20
):
    query = db.query(SecurityScan).filter(
        SecurityScan.user_id == user_id
    )

    if scan_type:
        query = query.filter(
            SecurityScan.scan_type == scan_type
        )

    total = query.count()

    scans = (
        query.order_by(SecurityScan.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "total": total,
        "scans": scans
    }
