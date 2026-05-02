DISEASES = {
    "Leaf Blight": {
        "cause": "Fungal infection caused by high humidity",
        "treatment": "Apply fungicide and avoid excess watering"
    },
    "Powdery Mildew Fruit": {
        "cause": "White fungal growth on leaves",
        "treatment": "Use sulfur spray and improve air circulation"
    },
     "Gray Mold (Botrytis Fruit Rot)": {
        "cause": "Fungal infection favored by cool, wet weather and poor airflow",
        "treatment": "Remove infected fruit and apply fungicide; reduce moisture"
    },

    "Leaf Spot": {
        "cause": "Fungal pathogen causing small purple or brown spots on leaves",
        "treatment": "Remove infected leaves and apply copper-based fungicide"
    },

    "Leaf Scorch": {
        "cause": "Fungal disease causing reddish-purple spots that dry out leaf edges",
        "treatment": "Improve plant spacing and apply appropriate fungicide"
    },

    "Root Rot": {
        "cause": "Soil-borne fungi due to poor drainage and overwatering",
        "treatment": "Improve soil drainage and avoid overwatering"
    },

    "Verticillium Wilt": {
        "cause": "Soil fungus blocking water transport in the plant",
        "treatment": "Use resistant varieties and rotate crops"
    },

    "Anthracnose Fruit Rot": {
        "cause": "Fungal infection spreading rapidly in warm, humid conditions",
        "treatment": "Remove infected plants and apply fungicide early"
    },

    "Red Stele Root Disease": {
        "cause": "Water-mold pathogen attacking roots in saturated soils",
        "treatment": "Plant in raised beds and use disease-free plants"
    },
    "Healthy Fruit": {
        "cause": "No disease detected",
        "treatment": "No action required"
    }
}

def get_suggestion(disease):
    info = DISEASES.get(disease)
    if info:
        return f"Cause: {info['cause']} | Treatment: {info['treatment']}"
    return "No suggestion available"
