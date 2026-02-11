from fastapi import APIRouter

router = APIRouter()

NO_FLY_KEYWORDS = ["airport", "defense", "military", "border"]

@router.post("/check/compliance")
def check_compliance(
    drone_weight: float,
    purpose: str,      # commercial / recreational
    location: str      # location name
):
    location_lower = location.lower()
    purpose_lower = purpose.lower()

    for keyword in NO_FLY_KEYWORDS:
        if keyword in location_lower:
            return {
                "allowed": False,
                "reason": f"Flying near {keyword} areas is prohibited",
                "permit_required": "Special government permission"
            }

    if purpose_lower not in ["commercial", "recreational"]:
        return {
            "allowed": False,
            "reason": "Invalid purpose type",
            "permit_required": "Specify commercial or recreational"
        }

    if purpose_lower == "commercial":
        if drone_weight > 2:
            return {
                "allowed": True,
                "reason": "Commercial flight allowed with restrictions",
                "permit_required": "DGCA license, drone registration, flight permission"
            }
        else:
            return {
                "allowed": True,
                "reason": "Light commercial drone allowed",
                "permit_required": "Drone registration"
            }

    return {
        "allowed": True,
        "reason": "Recreational flight allowed in permitted areas",
        "permit_required": "Basic drone registration"
    }
