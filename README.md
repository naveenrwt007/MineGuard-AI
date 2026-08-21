# ⛏️ MineGuard AI

> **AI-Powered Rockfall Risk Prediction & Early Warning System for Open-Pit Mines**

MineGuard AI is a multimodal AI-based mine safety system designed to predict, analyze, and visualize **rockfall risk in open-pit mines**.

It combines **geotechnical sensors, environmental conditions, computer vision, temporal UAV imagery, machine learning, and explainable AI (SHAP)** to provide zone-wise risk assessment, visual evidence, recommended actions, and early-warning alerts.

---

## 🎯 Problem Statement

Open-pit mine slopes are continuously exposed to environmental and geological factors such as:

- Heavy rainfall

- Increasing pore-water pressure

- Rock displacement

- Rock strain

- Ground vibration

- Surface cracks

- Progressive slope deformation

Traditional monitoring can depend heavily on manual inspection or isolated sensor readings.

**MineGuard AI combines multiple sources of evidence into a single intelligent monitoring and early-warning system.**

---

## 💡 Proposed Solution

MineGuard AI follows a multimodal pipeline:

```text

               ┌─────────────────────────┐

               │ Sensors + Environment   │

               └────────────┬────────────┘

                            │

                            │

Slope Image ──→ ResNet18 ──→ Crack Score

                            │

                            │

UAV Before + UAV After      │

          │                 │

          ↓                 │

    SIFT Features           │

          ↓                 │

       RANSAC               │

          ↓                 │

     Homography             │

          ↓                 │

 Image Registration         │

          ↓                 │

 Surface Change Score ──────┤

                            │

                            ▼

                  ┌───────────────────┐

                  │ Multimodal Fusion │

                  └─────────┬─────────┘

                            │

                            ▼

                    ML Risk Engine

                            │

                            ▼

                     SHAP Explanation

                            │

                            ▼

             LOW / MODERATE / HIGH / CRITICAL

                            │

                            ▼

               Recommended Safety Actions

                            │

                            ▼

                       🚨 Alerts

```

---

# ✨ Features

## 🧠 AI Rockfall Risk Prediction

MineGuard AI analyzes multiple geological, environmental, and visual features to estimate the probability of rockfall for individual mine zones.

### Risk Levels

| Risk Level | Meaning |

|---|---|

| 🟢 **LOW** | Normal monitoring |

| 🟡 **MODERATE** | Increased observation required |

| 🟠 **HIGH** | Immediate inspection recommended |

| 🔴 **CRITICAL** | Emergency intervention required |

Example:

```text

MineGuard AI | Zone_C

Risk Probability: 75.3%

Risk Level: CRITICAL

Sensor Status: HEALTHY

```

---

## 📡 Sensor & Environmental Monitoring

The risk model can process features such as:

- Slope angle

- Elevation

- Aspect

- Hourly rainfall

- 6-hour rainfall

- 24-hour rainfall

- Temperature

- Vibration

- Displacement

- Displacement rate

- Rock strain

- Pore pressure

- Sensor quality

---

## 🔍 AI-Based Crack Detection

MineGuard AI uses a **ResNet18-based computer vision model** to analyze rock/slope images.

```text

Rock / Slope Image

        │

        ▼

     ResNet18

        │

        ▼

Crack Classification

        │

        ▼

 Crack Probability

        │

        ▼

   crack_score

```

The resulting `crack_score` is automatically passed to the multimodal risk engine.

### Prototype Validation Results

```text

Confusion Matrix

[[100   0]

 [  0 104]]

Validation Accuracy: 100%

Misclassified Images: 0

```

External normal-rock evaluation:

```text

Accuracy: 1.0

Mean Crack Probability: 0.0173

```

> **Note:** These results represent the current prototype dataset/validation split and do not imply 100% accuracy under real mine-site conditions.

---

## 🛰️ UAV Surface Change Detection

MineGuard AI can compare UAV images captured at different times to identify potential changes in a mine slope.

### Pipeline

```text

BEFORE UAV Image

        +

 AFTER UAV Image

        │

        ▼

 SIFT Feature Detection

        │

        ▼

   Feature Matching

        │

        ▼

      RANSAC

        │

        ▼

    Homography

        │

        ▼

 Image Registration

        │

        ▼

 Valid Overlap Mask

        │

        ▼

 Difference Analysis

        │

        ▼

Surface Change Score

```

### Prototype Result

```text

Before: DJI_1459.JPG

After:  DJI_1669.JPG

Image Similarity: 0.9282

Good Matches: 70

RANSAC Inliers: 37

Inlier Ratio: 0.529

Valid Overlap: 80.8%

Changed Area: 3.08%

Surface Change Score: 12.7%

Change Level: MODERATE CHANGE

```

> Surface-change detection represents **visual change evidence**. Lighting, vegetation, moisture, camera viewpoint, and residual parallax may also affect image differences.

---

## 🔗 Multimodal AI Fusion

MineGuard AI combines information from multiple sources instead of relying on a single sensor or image.

```text

Rainfall ────────────────┐

Pore Pressure ───────────┤

Displacement ────────────┤

Rock Strain ─────────────┤

Vibration ───────────────┤

Terrain Features ────────┤

                         ├──→ ML Risk Engine

Crack Score ─────────────┤

                         │

Surface Change Score ────┘

```

The system automatically replaces placeholder visual values with **real image-derived crack and surface-change scores** during multimodal analysis.

---

## 🔎 Explainable AI with SHAP

MineGuard AI uses **SHAP** to explain the factors influencing a risk prediction.

Example:

```text

WHY IS THIS ZONE RISKY?

• 24-hour rainfall

• Rock strain

• Pore pressure

• Crack severity

• 6-hour rainfall

```

This allows mine engineers and safety personnel to understand **why the AI raised an alert**, instead of receiving only a probability.

---

## 🚨 Intelligent Alert System

MineGuard AI converts model predictions into actionable safety information.

Example:

```text

ALERT

P1 — CRITICAL rockfall risk detected in Zone_C

```

Recommended actions may include:

```text

• Restrict access immediately

• Move workers and equipment outside the hazard zone

• Conduct urgent geotechnical inspection

• Activate site emergency response procedures

```

---

## 🗺️ Interactive Mine Risk Map

The frontend includes an interactive **Leaflet-based geospatial risk map**.

Mine zones are visualized according to their current risk:

```text

🟢 LOW

🟡 MODERATE

🟠 HIGH

🔴 CRITICAL

```

Each zone can display:

- Risk probability

- Risk level

- Sensor status

- Important risk factors

- Recommended actions

> Current map coordinates are demonstration coordinates. Real deployment would use actual georeferenced mine benches/zones.

---

# 🖥️ Dashboard

The MineGuard AI React dashboard provides:

- Mine monitoring status

- Backend connectivity status

- Zone-wise risk cards

- Interactive mine risk map

- Environmental monitoring

- Geotechnical sensor readings

- Crack analysis

- Surface-change analysis

- Multimodal AI assessment

- SHAP explanations

- Recommended actions

- Active alerts

- Manual multimodal analysis interface

---

# 🏗️ System Architecture

```text

┌─────────────────────────────────────────────┐

│                DATA SOURCES                 │

├─────────────────────────────────────────────┤

│ Sensors │ Weather │ Terrain │ UAV │ Images │

└────┬────────┬────────┬────────┬─────────────┘

     │        │        │        │

     ▼        ▼        ▼        ▼

┌─────────────────────────────────────────────┐

│            DATA PROCESSING LAYER            │

│                                             │

│ Sensor Processing │ CV │ Image Registration│

└──────────────────────┬──────────────────────┘

                       │

                       ▼

              ┌─────────────────┐

              │ Multimodal Data │

              │     Fusion      │

              └────────┬────────┘

                       │

                       ▼

              ┌─────────────────┐

              │ ML Risk Engine  │

              └────────┬────────┘

                       │

             ┌─────────┴─────────┐

             ▼                   ▼

      SHAP Explanation       Risk Level

             │                   │

             └─────────┬─────────┘

                       ▼

                 Alert Engine

                       │

                       ▼

              FastAPI REST API

                       │

                       ▼

                React Dashboard

                       │

                       ▼

             Mine Safety Team

```

---

# 🛠️ Technology Stack

## Machine Learning

![Python](https://img.shields.io/badge/Python-3.x-blue)

![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red)

![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)

- Python

- PyTorch

- Torchvision

- Scikit-learn

- SHAP

- Pandas

- NumPy

## Computer Vision

- OpenCV

- ResNet18

- SIFT

- RANSAC

- Homography

- PIL

## Backend

![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)

- FastAPI

- Uvicorn

- Pydantic

- Python Multipart

## Frontend

![React](https://img.shields.io/badge/React-Frontend-61DAFB)

![Vite](https://img.shields.io/badge/Vite-Build%20Tool-646CFF)

- React.js

- Vite

- Leaflet

- React Leaflet

- CSS

---

# 📁 Project Structure

```text

MineGuard-AI/

│

├── backend/

│   ├── app/

│   │   ├── main.py

│   │   ├── schemas.py

│   │   │

│   │   ├── routes/

│   │   │   ├── risk.py

│   │   │   ├── vision.py

│   │   │   └── multimodal.py

│   │   │

│   │   └── services/

│   │       ├── risk_service.py

│   │       ├── vision_service.py

│   │       └── multimodal_service.py

│   │

│   └── requirements.txt

│

├── frontend/

│   ├── src/

│   │   ├── components/

│   │   │   ├── AnalysisForm.jsx

│   │   │   └── MineMap.jsx

│   │   │

│   │   ├── services/

│   │   │   └── api.js

│   │   ├── App.jsx

│   │   ├── App.css

│   │   ├── index.css

│   │   └── main.jsx

│   │

│   └── package.json

│

├── ml/

│   ├── risk_engine/

│   │

│   ├── vision/

│   │   ├── model.py

│   │   ├── inference.py

│   │   └── surface_change.py

│   │

│   └── notebooks/

│

├── data/

│   └── images/

│

└── README.md

```

---

📦 Datasets & Data Sources

MineGuard AI uses multiple data sources for its risk-prediction, crack-detection, and UAV surface-change modules.

Important: Large datasets are not included directly in this repository. Download the required datasets from their original sources and place them in the appropriate local directories before training or reproducing the experiments.

1. 🪨 Rock Crack Classification Dataset

Purpose: Training and validating the ResNet18-based crack/no-crack image classifier.

The current prototype uses rock/slope images organized into two classes:

Crack — images containing visible rock/surface cracks

No Crack / Normal Rock — normal rock-surface images used as negative samples

Prototype data included approximately 510 crack images, together with normal-rock imagery used to build the binary classification dataset.

Dataset source / download:

[ADD EXACT CRACK DATASET NAME AND PUBLIC DOWNLOAD URL HERE]

Recommended local structure:

```text
data/
└── crack_dataset/
    ├── crack/
    └── no_crack/
```

Add the exact public dataset page above so another user can download the same source data without searching for it manually.

2. 🛰️ Rocktopo UAV / Normal Rock Imagery

Purpose:

Providing normal/non-crack rock imagery

UAV-based temporal surface-change experiments

External evaluation of the crack classifier

The prototype uses two UAV image collections:

UAV Set

Images

UAV_240924

548

UAV_250924

568

Total

1,116

Dataset source / download:

Rocktopo UAV Dataset
[ADD EXACT PUBLIC DATASET/REPOSITORY URL HERE]

Expected local structure:

```text
data/
└── normal_rock/
    ├── UAV_240924/
    │   ├── DJI_....JPG
    │   └── ...
    └── UAV_250924/
        ├── DJI_....JPG
        └── ...
```

For the prototype surface-change example, images from the two acquisition sets are treated as before/after observations and processed using:

SIFT → Feature Matching → RANSAC → Homography
     → Image Registration → Difference Analysis
     → Surface Change Score

The two UAV folders contain different image counts and do not have exact one-to-one matching filenames. Image pairs therefore need to be selected/matched appropriately before temporal comparison.

3. 📡 Sensor & Geotechnical Risk Data

Purpose: Training/testing the machine-learning rockfall risk engine.

The risk model works with environmental, terrain, and geotechnical attributes such as:

Slope Angle
Elevation
Aspect
Hourly Rainfall
6-hour Rainfall
24-hour Rainfall
Temperature
Vibration
Displacement
Displacement Rate
Rock Strain
Pore Pressure
Sensor Quality
Crack Score
Surface Change Score

Dataset source / generation method:

[ADD EXACT SENSOR DATASET SOURCE / DOWNLOAD URL HERE]

OR, if the prototype data was synthetically generated:

[ADD THE DATA-GENERATION SCRIPT/NOTE AND PARAMETERS HERE]

If synthetic or simulated sensor observations are used, clearly state this when reproducing results. They should not be presented as measurements collected from a deployed mine site.

4. 🔄 How the Datasets Are Used Together

Sensor / Environmental Data ───────────┐
                                       │
Rock / Slope Images → ResNet18         ├──→ Multimodal Risk Engine
                     → Crack Score     │
                                       │
UAV Before + After → Surface Change ───┘
                     Score
                              │
                              ▼
                      Risk Prediction
                              │
                              ▼
                      SHAP Explanation
                              │
                              ▼
              LOW / MODERATE / HIGH / CRITICAL

Dataset Reproducibility Checklist

Before running the complete MineGuard AI pipeline, verify that:

The crack/no-crack image dataset has been downloaded.

UAV_240924 and UAV_250924 are available locally.

The sensor/risk dataset or its generation script is available.

Dataset paths in the notebooks/scripts match your local directory structure.

Large datasets and generated model artifacts are excluded from Git where appropriate.

Reproducibility: Replace every [ADD ...] placeholder above with the exact original dataset URL before publishing the repository. This ensures another developer can locate the same data sources and reproduce the project.

# 🌐 API Endpoints

| Method | Endpoint | Description |

|:---:|---|---|

| `GET` | `/` | MineGuard API information |

| `GET` | `/health` | Backend health check |

| `POST` | `/api/predict` | Sensor-based rockfall prediction |

| `POST` | `/api/analyze-image` | AI crack analysis |

| `POST` | `/api/surface-change` | UAV temporal change analysis |

| `POST` | `/api/multimodal-predict` | Complete multimodal risk assessment |

FastAPI Swagger documentation:

```text

http://127.0.0.1:8000/docs

```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash

git clone <YOUR-GITHUB-REPOSITORY-URL>

cd MineGuard-AI

```

---

## 2. Backend Setup

Install dependencies:

```bash

pip install -r backend/requirements.txt

```

Start the FastAPI backend:

```bash

cd backend

uvicorn app.main:app --reload

```

Backend runs at:

```text

http://127.0.0.1:8000

```

API documentation:

```text

http://127.0.0.1:8000/docs

```

---

## 3. Frontend Setup

Open another terminal:

```bash

cd frontend

npm install

npm run dev

```

The frontend will typically run at:

```text

http://localhost:5173

```

Keep both the **FastAPI backend** and **React frontend** running.

---

# 🧪 Running Multimodal Analysis

From the dashboard, enter the required:

### Terrain Information

- Zone

- Slope

- Elevation

- Aspect

### Environmental Information

- Hourly rainfall

- 6-hour rainfall

- 24-hour rainfall

- Temperature

### Geotechnical Sensor Information

- Vibration

- Displacement

- Displacement rate

- Rock strain

- Pore pressure

- Sensor quality

### Visual Evidence

Upload:

1. **Slope / Crack Image**

2. **UAV Before Image**

3. **UAV After Image**

Then select:

```text

Run Multimodal Analysis

```

MineGuard AI will execute:

```text

Crack Detection

      +

Surface Change Analysis

      +

Sensor / Environmental Data

      ↓

Multimodal Fusion

      ↓

Risk Prediction

      ↓

SHAP Explanation

      ↓

Recommended Action

      ↓

Alert

```

---

# 📊 Experimental Results

## Crack Classification

| Metric | Result |

|---|---:|

| Validation Images | 204 |

| Crack Images | 100 |

| No-Crack Images | 104 |

| Correct Predictions | 204 |

| Validation Accuracy | **100%** |

| Misclassified Images | **0** |

> This is performance on the current prototype validation data, not a claim of real-world mine-site accuracy.

---

## UAV Surface Change

| Metric | Result |

|---|---:|

| Image Similarity | 0.9282 |

| Good Feature Matches | 70 |

| RANSAC Inliers | 37 |

| Inlier Ratio | 0.529 |

| Valid Image Overlap | 80.8% |

| Changed Area | 3.08% |

| Surface Change Score | 12.7% |

| Classification | **MODERATE CHANGE** |

---

# ⚠️ Current Limitations

MineGuard AI is currently a **research and hackathon prototype**.

Current limitations include:

- Crack detection requires broader independent field validation.

- UAV change detection can be affected by illumination and camera viewpoint.

- Visual surface change does not automatically indicate geological instability.

- A dedicated loose-rock computer-vision detector is not yet implemented.

- Current map coordinates are demonstration coordinates.

- Real deployment requires calibrated mine-site sensors.

- Risk models require site-specific validation and retraining.

> MineGuard AI is intended as a **decision-support and early-warning prototype**, not a replacement for qualified geotechnical assessment.

---

# 🔮 Future Scope

- 📡 Real-time IoT sensor ingestion

- 🛰️ Automated drone inspection

- 🪨 Dedicated loose-rock detection

- 🗺️ Real mine GIS integration

- 📊 Historical risk trend analysis

- 🚨 SMS / Email / emergency notifications

- 🗄️ PostGIS spatial database

- 🌧️ Live weather integration

- 📱 Mobile monitoring application

- 🧠 Continuous model retraining

- ⚡ Edge AI deployment

- 🔄 Real-time dynamic mine-zone monitoring

---

# 🎯 Impact

MineGuard AI aims to help mining operations:

- Detect potential instability earlier

- Reduce dependence on manual inspection

- Combine heterogeneous monitoring data

- Prioritize high-risk mine zones

- Improve explainability of AI predictions

- Generate actionable early warnings

- Improve worker and equipment safety

---

# 📜 Disclaimer

MineGuard AI is an educational and research prototype developed for hackathon purposes.

Predictions generated by the system should **not be used as the sole basis for real-world mine evacuation or geotechnical safety decisions** without appropriate field validation and expert assessment.

---

# ⭐ MineGuard AI

### **Predict Early. Explain Clearly. Act Before Failure.**

If you find this project useful, consider giving the repository a ⭐.