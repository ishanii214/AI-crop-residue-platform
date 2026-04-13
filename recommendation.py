RECOMMENDATIONS = {
    "paddy_residue": {
        "pathway": "Biogas production or composting",
        "reason": "Paddy straw has high cellulose content, ideal for anaerobic digestion or organic compost.",
        "market_value": "₹1,500–2,500 per tonne"
    },
    "wheat_stubble": {
        "pathway": "Mulching or compost",
        "reason": "Wheat stubble retains soil moisture effectively and enriches soil when composted.",
        "market_value": "₹1,000–2,000 per tonne"
    },
    "maize_stover": {
        "pathway": "Biogas or biochar",
        "reason": "Maize stover has high energy density suitable for biogas plants or biochar production.",
        "market_value": "₹1,200–2,200 per tonne"
    },
    "sugarcane_trash": {
        "pathway": "Co-generation or field mulch",
        "reason": "Sugarcane trash has high calorific value ideal for co-generation power plants.",
        "market_value": "₹800–1,500 per tonne"
    }
}


def get_recommendation(label: str) -> dict:
    return RECOMMENDATIONS.get(label, {
        "pathway": "No recommendation available",
        "reason": "",
        "market_value": ""
    })
