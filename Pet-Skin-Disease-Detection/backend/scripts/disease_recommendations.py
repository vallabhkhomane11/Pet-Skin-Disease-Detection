"""
Provides AI-driven recommendations for pet skin diseases.
"""

# Cat disease recommendations
CAT_RECOMMENDATIONS = {
    "Flea Allergy": {
        "treatment": [
            "Use vet-approved flea treatment products",
            "Regular bathing with anti-flea shampoo",
            "Treat all pets in the household"
        ],
        "home_care": [
            "Regular grooming to check for fleas",
            "Vacuum frequently to remove flea eggs",
            "Wash pet bedding in hot water weekly"
        ],
        "vet_visit": [
            "If severe scratching persists",
            "If skin becomes infected",
            "If cat develops hot spots"
        ],
        "prevention": [
            "Monthly flea prevention medication",
            "Regular house cleaning",
            "Check other pets regularly"
        ],
        "severity": "Moderate"
    },
    "Ringworm": {
        "treatment": [
            "Anti-fungal medications prescribed by vet",
            "Topical treatment creams",
            "Environmental decontamination"
        ],
        "home_care": [
            "Isolate infected pet from others",
            "Clean and disinfect living areas",
            "Wear gloves when handling infected areas"
        ],
        "vet_visit": [
            "As soon as circular patches appear",
            "If lesions worsen or spread",
            "If human family members show symptoms"
        ],
        "prevention": [
            "Regular health check-ups",
            "Keep living area clean and dry",
            "Avoid contact with infected animals"
        ],
        "severity": "High - Zoonotic potential"
    },
    "Scabies": {
        "treatment": [
            "Prescription anti-parasitic medication",
            "Medicated baths",
            "Environmental treatment"
        ],
        "home_care": [
            "Isolate infected pet",
            "Monitor for intense scratching",
            "Keep affected areas clean"
        ],
        "vet_visit": [
            "Immediately upon suspicion",
            "If symptoms worsen",
            "For follow-up treatment"
        ],
        "prevention": [
            "Avoid contact with infected animals",
            "Regular vet check-ups",
            "Maintain good hygiene"
        ],
        "severity": "High - Highly contagious"
    }
}

# Dog disease recommendations
DOG_RECOMMENDATIONS = {
    "Dermatitis": {
        "treatment": [
            "Anti-inflammatory medications",
            "Antihistamines if allergic",
            "Medicated shampoos"
        ],
        "home_care": [
            "Regular bathing with prescribed shampoo",
            "Keep affected areas clean and dry",
            "Use an e-collar if excessive scratching"
        ],
        "vet_visit": [
            "If symptoms persist over a week",
            "If skin becomes infected",
            "If dog shows signs of distress"
        ],
        "prevention": [
            "Identify and avoid allergens",
            "Regular grooming",
            "Balanced diet with omega fatty acids"
        ],
        "severity": "Moderate"
    },
    "Demodicosis": {
        "treatment": [
            "Oral or topical anti-parasitic medication",
            "Medicated dips",
            "Supporting immune system supplements"
        ],
        "home_care": [
            "Regular medication application",
            "Keep skin clean and dry",
            "Monitor for secondary infections"
        ],
        "vet_visit": [
            "For initial treatment plan",
            "Regular follow-ups",
            "If condition worsens"
        ],
        "prevention": [
            "Regular vet check-ups",
            "Good nutrition",
            "Stress management"
        ],
        "severity": "Moderate to High"
    },
    "Fungal Infections": {
        "treatment": [
            "Anti-fungal medications",
            "Medicated shampoos or creams",
            "Environmental cleaning"
        ],
        "home_care": [
            "Regular application of prescribed medications",
            "Keep affected areas clean and dry",
            "Prevent licking of affected areas"
        ],
        "vet_visit": [
            "For proper diagnosis",
            "If spreading or worsening",
            "For treatment adjustment"
        ],
        "prevention": [
            "Keep skin clean and dry",
            "Regular grooming",
            "Avoid contaminated environments"
        ],
        "severity": "Moderate"
    },
    "Hypersensitivity": {
        "treatment": [
            "Antihistamines",
            "Corticosteroids if prescribed",
            "Immunotherapy for severe cases"
        ],
        "home_care": [
            "Avoid known allergens",
            "Regular bathing with hypoallergenic shampoo",
            "Monitor and record triggers"
        ],
        "vet_visit": [
            "For allergy testing",
            "If symptoms are severe",
            "For treatment adjustment"
        ],
        "prevention": [
            "Identify and avoid triggers",
            "Regular cleaning of living space",
            "Maintain proper diet"
        ],
        "severity": "Moderate to High"
    },
    "Ringworm": {
        "treatment": [
            "Anti-fungal medications",
            "Topical treatments",
            "Environmental decontamination"
        ],
        "home_care": [
            "Isolate infected pet",
            "Apply prescribed medications",
            "Clean and disinfect environment"
        ],
        "vet_visit": [
            "For confirmed diagnosis",
            "If not improving with treatment",
            "For follow-up assessment"
        ],
        "prevention": [
            "Regular health check-ups",
            "Avoid contact with infected animals",
            "Maintain clean environment"
        ],
        "severity": "High - Zoonotic potential"
    }
}

def get_recommendations(species, condition):
    """
    Get AI recommendations for a specific pet skin condition.
    
    Args:
        species: 'cat' or 'dog'
        condition: The diagnosed skin condition
        
    Returns:
        dict: Recommendations for the condition
    """
    if species.lower() == 'cat':
        return CAT_RECOMMENDATIONS.get(condition, {
            "treatment": ["Please consult a veterinarian for proper diagnosis and treatment"],
            "home_care": ["Monitor the condition", "Keep the area clean"],
            "vet_visit": ["Schedule a check-up for proper diagnosis"],
            "prevention": ["Regular vet check-ups", "Maintain good hygiene"],
            "severity": "Unknown - Please consult vet"
        })
    else:  # dog
        return DOG_RECOMMENDATIONS.get(condition, {
            "treatment": ["Please consult a veterinarian for proper diagnosis and treatment"],
            "home_care": ["Monitor the condition", "Keep the area clean"],
            "vet_visit": ["Schedule a check-up for proper diagnosis"],
            "prevention": ["Regular vet check-ups", "Maintain good hygiene"],
            "severity": "Unknown - Please consult vet"
        })