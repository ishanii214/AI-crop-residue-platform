# Average residue generated per acre (tonnes) and CO2 emission factor
RESIDUE_PER_ACRE = 2.5       # tonnes of residue per acre
CO2_FACTOR = 1.4             # tonnes of CO2 per tonne of residue burned
CREDIT_RATE = 1000           # Rs per tonne CO2 avoided


def calculate_carbon_impact(acres: float) -> dict:
    tonnes_of_residue = acres * RESIDUE_PER_ACRE
    co2_avoided = tonnes_of_residue * CO2_FACTOR
    credit_value = co2_avoided * CREDIT_RATE
    return {
        "residue_tonnes": round(tonnes_of_residue, 2),
        "co2_avoided": round(co2_avoided, 2),
        "credit_value": round(credit_value, 2)
    }
