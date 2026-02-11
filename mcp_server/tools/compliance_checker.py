"""
Compliance Checker Tool
Checks drone operations against Indian DGCA regulations
"""

def check_compliance(drone_weight: float, max_altitude: int, use_case: str, 
                    location: str, has_camera: bool) -> dict:
    """
    Check compliance with Indian DGCA drone regulations
    
    Args:
        drone_weight: Total drone weight in kg
        max_altitude: Maximum planned altitude in meters
        use_case: Intended use case
        location: Operating location (urban/rural/restricted)
        has_camera: Whether drone has camera/payload
    
    Returns:
        Dictionary with compliance status, required permits, and recommendations
    """
    
    violations = []
    warnings = []
    required_permits = []
    restrictions = []
    compliance_items = []
    
    if drone_weight <= 0.25:
        weight_category = "Nano"
        weight_limit_compliant = True
        compliance_items.append("✓ Nano category (<250g) - Minimal regulations")
    elif drone_weight <= 2:
        weight_category = "Micro"
        weight_limit_compliant = True
        compliance_items.append("✓ Micro category (250g-2kg)")
    elif drone_weight <= 25:
        weight_category = "Small"
        weight_limit_compliant = True
        compliance_items.append("✓ Small category (2kg-25kg)")
    elif drone_weight <= 150:
        weight_category = "Medium"
        weight_limit_compliant = True
        compliance_items.append("✓ Medium category (25kg-150kg)")
    else:
        weight_category = "Large"
        weight_limit_compliant = False
        violations.append("❌ Drone weight exceeds 150kg - Requires special approval")
    
    altitude_compliant = max_altitude <= 120
    if max_altitude <= 120:
        compliance_items.append(f"✓ Altitude {max_altitude}m within permitted limit (120m)")
    elif max_altitude <= 400:
        warnings.append(f"⚠️ Altitude {max_altitude}m requires special permission (>120m)")
        required_permits.append("Altitude Exemption (120m-400m)")
    else:
        violations.append(f"❌ Altitude {max_altitude}m exceeds maximum limit (400m)")
    
    if drone_weight > 0.25:
        required_permits.append("Digital Sky Platform Registration")
        required_permits.append("Unique Identification Number (UIN)")
        compliance_items.append("⚠️ Registration mandatory on Digital Sky Platform")
    else:
        compliance_items.append("✓ No registration required for Nano drones")
    
    if drone_weight > 2:
        required_permits.append("Remote Pilot License")
        compliance_items.append("⚠️ Remote Pilot License required for >2kg drones")
    elif drone_weight > 0.25:
        required_permits.append("Remote Pilot Certificate (online)")
        compliance_items.append("ℹ️ Remote Pilot Certificate recommended")
    
    location_lower = location.lower()
    if "airport" in location_lower or "military" in location_lower or "restricted" in location_lower:
        violations.append("❌ Cannot operate in restricted zones (airports, military, government areas)")
        restrictions.append("No-fly zone detected. Permission required from relevant authority.")
    elif "urban" in location_lower or "city" in location_lower:
        warnings.append("⚠️ Urban operations require permission and strict compliance")
        restrictions.append("Urban area: Maintain safe distance from people and property")
        required_permits.append("Permission from Local Administration")
    elif "rural" in location_lower:
        compliance_items.append("✓ Rural operations have fewer restrictions")
    
    if has_camera:
        if drone_weight <= 0.25:
            compliance_items.append("✓ Nano drone with camera - No special permit")
        else:
            restrictions.append("Camera operations: Follow privacy guidelines and data protection laws")
            warnings.append("⚠️ Aerial photography requires adherence to privacy norms")
    
    use_case_lower = use_case.lower()
    
    if "delivery" in use_case_lower or "cargo" in use_case_lower:
        required_permits.append("BVLOS (Beyond Visual Line of Sight) approval")
        required_permits.append("Type Certificate for drone model")
        warnings.append("⚠️ Commercial delivery requires BVLOS and Type Certificate")
    
    if "agriculture" in use_case_lower or "crop" in use_case_lower or "spray" in use_case_lower:
        compliance_items.append("✓ Agricultural operations are encouraged with subsidies")
        required_permits.append("Pesticide spraying license (if applicable)")
    
    if "surveillance" in use_case_lower or "security" in use_case_lower:
        required_permits.append("Security clearance for surveillance operations")
        restrictions.append("Surveillance: Obtain consent in private property areas")
    
    mandatory_requirements = [
        "Third-party insurance (mandatory for commercial operations)",
        "No-Permission-No-Takeoff (NPNT) compliance",
        "Geo-fencing enabled",
        "Return-to-home feature functional"
    ]
    
    if drone_weight > 0.25 and "commercial" in use_case_lower:
        required_permits.append("Third-party Insurance")
    
    violation_count = len(violations)
    warning_count = len(warnings)
    
    if violation_count == 0 and warning_count == 0:
        compliance_status = "Fully Compliant"
        compliance_percentage = 100
    elif violation_count == 0:
        compliance_status = "Compliant with Warnings"
        compliance_percentage = 85
    elif violation_count <= 2:
        compliance_status = "Partially Compliant"
        compliance_percentage = 60
    else:
        compliance_status = "Non-Compliant"
        compliance_percentage = 30
    
    recommendations = []
    
    if violation_count > 0:
        recommendations.append(f"❗ Fix {violation_count} critical violation(s) before operations")
    
    if warning_count > 0:
        recommendations.append(f"⚠️ Address {warning_count} warning(s) to ensure full compliance")
    
    if drone_weight > 0.25:
        recommendations.append("📋 Register on Digital Sky Platform: https://digitalsky.dgca.gov.in/")
    
    if drone_weight > 2:
        recommendations.append("🎓 Obtain Remote Pilot License from DGCA-authorized training organizations")
    
    recommendations.append("📖 Review Drone Rules 2021 for complete guidelines")
    recommendations.append("🔍 Check no-fly zones on Digital Sky Platform before each flight")
    
    if has_camera:
        recommendations.append("🔒 Ensure compliance with IT Act 2000 for data protection")
    
    next_steps = []
    if "Digital Sky Platform Registration" in required_permits:
        next_steps.append("1. Apply for UIN on Digital Sky Platform")
    if "Remote Pilot License" in required_permits:
        next_steps.append("2. Complete Remote Pilot Training and exam")
    if len(required_permits) > 2:
        next_steps.append("3. Obtain all required permits before operations")
    next_steps.append("4. Conduct pre-flight checklist for compliance")
    next_steps.append("5. Maintain flight logs as per DGCA requirements")
    
    return {
        "compliance_summary": {
            "status": compliance_status,
            "compliance_percentage": compliance_percentage,
            "weight_category": weight_category,
            "violations": violation_count,
            "warnings": warning_count,
            "can_operate": violation_count == 0
        },
        "weight_classification": {
            "category": weight_category,
            "weight_kg": drone_weight,
            "compliant": weight_limit_compliant
        },
        "altitude_check": {
            "planned_altitude_m": max_altitude,
            "max_allowed_m": 120,
            "compliant": altitude_compliant,
            "special_permission_required": max_altitude > 120
        },
        "location_analysis": {
            "location_type": location,
            "restrictions_applicable": len(restrictions) > 0,
            "details": restrictions if restrictions else ["No specific restrictions"]
        },
        "required_permits": required_permits if required_permits else ["None for Nano drones"],
        "mandatory_requirements": mandatory_requirements,
        "compliance_checklist": compliance_items,
        "violations": violations if violations else ["None"],
        "warnings": warnings if warnings else ["None"],
        "recommendations": recommendations,
        "next_steps": next_steps,
        "useful_links": {
            "digital_sky": "https://digitalsky.dgca.gov.in/",
            "drone_rules_2021": "https://www.dgca.gov.in/digigov-portal/?page=jsp/dgca/homePage/homePage.jsp",
            "training_organizations": "https://digitalsky.dgca.gov.in/rpto-list"
        }
    }
