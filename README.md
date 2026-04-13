# AI Crop Residue to Value Platform 🌾

India burns 20-25% of 500M tonnes of crop residue annually, causing severe
air pollution and wasting ₹5,000-15,000/acre of potential farmer income.
This platform helps farmers monetise residue instead of burning it.

## How It Works
1. Farmer uploads a field photo
2. MobileNetV2 model classifies the residue type
3. Recommendation engine suggests the best monetisation pathway
4. Carbon calculator estimates CO₂ avoided and carbon credit value

## Current Features
- 📸 Identifies paddy, wheat, maize and sugarcane residue from field photos
- 💡 Recommends best conversion pathway (biogas / compost / biochar / mulch) with market value estimates
- 🌍 Calculates residue tonnage, CO₂ avoided and carbon credit value based on farm size

## Planned Features
- 🛒 Digital marketplace connecting farmers with verified buyers
- 🗣️ Multilingual voice interface for low-literacy rural users

## Model
- Architecture: MobileNetV2 (transfer learning)
- Dataset: 113 field images across 4 classes (paddy, wheat, maize, sugarcane)

## Project Structure
```
AI-crop-residue-platform/
├── app.py                  ← Streamlit UI (classification + display)
├── recommendation.py       ← Recommendation engine (pathways + market value)
├── carbon_calculator.py    ← Carbon impact and credit value estimator
├── requirements.txt        ← Python dependencies
├── model/
│   └── crop_residue_model.h5   ← trained MobileNetV2 model
├── notebook/
│   └── dataset-crop-residue.ipynb  ← model training notebook
└── README.md
```

## Tech
Python · TensorFlow · MobileNetV2 · Streamlit

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Sample Result
84% confidence on paddy residue → biogas recommendation → carbon credit estimate
