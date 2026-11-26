# Deepfake Video Detection Using CNN-LSTM

**DeepGuard AI – Deepfake Video Detection System** · *Detect Manipulated Videos with Deep Learning.*

> **Project status:** Phase 1 (environment and scaffolding) complete.
> **Model status: NOT TRAINED.** No accuracy figures are reported anywhere in this project until real training and evaluation have been run.
> A prediction is a model estimate, **not definitive proof** of authenticity.

---

## 1. Abstract
This project builds an end-to-end system that analyzes an uploaded video and estimates whether the visible face is REAL or FAKE (manipulated). A CNN extracts spatial features from each cropped face frame, an LSTM models how those features change over time, and a classifier outputs REAL/FAKE probabilities. When evidence is insufficient (no face, too few frames, low confidence) the system returns **UNCERTAIN / INSUFFICIENT EVIDENCE** instead of forcing a label.

## 2. Introduction
Face-manipulation techniques (face swap, reenactment, synthesis) make convincing fake videos easy to produce. Automated detection supports journalism, security, and research.

## 3. Problem Statement
Given a video, decide whether the face content is authentic or manipulated, and report how confident the model is, including when it cannot decide.

## 4. Existing System
Manual inspection and single-frame image classifiers. Single-frame methods ignore temporal cues such as flicker, inconsistent blending, and unnatural motion.

## 5. Proposed System
Frame sampling → face detection/cropping (224×224) → CNN features per frame → LSTM over the feature sequence → sigmoid classifier → calibrated uncertainty handling → Streamlit dashboard with a downloadable PDF report.

## 6. Objectives
- Real preprocessing, training, evaluation and prediction pipeline (no placeholder predictions).
- Leakage-safe dataset splits (by source video/identity).
- Honest reporting: genuine metrics only; "NOT TRAINED" when applicable.
- Privacy by default: uploaded videos are not stored.

## 7. Technologies Used
Python · TensorFlow/Keras · OpenCV · MediaPipe · Pillow · NumPy · Pandas · scikit-learn · Matplotlib · Plotly · Streamlit · ReportLab · Pytest

## 8. System Requirements
| Item | Minimum | Notes |
|---|---|---|
| Python | 3.10–3.12 | 3.11 recommended. **3.13 is not supported** by the pinned TensorFlow/MediaPipe |
| RAM | 8 GB | 16 GB recommended for full training |
| Disk | 10 GB free (dev) | Datasets are tens to hundreds of GB |
| GPU | Optional | CPU works; native Windows TensorFlow ≥2.11 has no GPU support (use WSL2 for GPU) |

## 9. Dataset Information
FaceForensics++, Celeb-DF, and DFDC are supported targets. They require access agreements and are large, so **nothing is downloaded automatically**. See `dataset/README.md`. Respect each dataset's license; do not redistribute.

## 10. System Architecture
```mermaid
flowchart LR
    A[Upload MP4] --> B[Validate]
    B --> C[Frame extraction - OpenCV]
    C --> D[Face detection and crop 224x224]
    D --> E[CNN feature extractor]
    E --> F[LSTM temporal model]
    F --> G[Sigmoid classifier]
    G --> H{Uncertainty check}
    H --> I[REAL]
    H --> J[FAKE]
    H --> K[INSUFFICIENT EVIDENCE]
```

## 11. CNN Explanation
Planned: MobileNetV2 (ImageNet transfer learning) + global average pooling → 1280-d vector per frame. Whether the backbone is frozen or fine-tuned is set in `config.yaml` and will be documented in `MODEL_ARCHITECTURE.md` (Phase 3).

## 12. LSTM Explanation
Planned: sequence of 20–30 feature vectors → LSTM (128 units) → Dropout → Dense → Sigmoid giving P(FAKE); P(REAL)=1−P(FAKE). Masking handles shorter sequences (Phase 4).

## 13. Preprocessing Workflow
Validate → sample every N frames (capped) → detect face → track the prominent face → crop with margin → resize 224×224 → normalize → temporal sequence (Phase 2).

## 14. Training Instructions
*Available in Phase 5.* Two profiles exist in `config.yaml`: `dev` (tiny, smoke tests only, results are not meaningful) and `full`.

## 15. Evaluation Methodology
Accuracy, precision, recall, F1, confusion matrix, ROC-AUC, FPR/FNR on held-out test videos, plus cross-dataset testing where possible (Phase 6).

## 16. Application Setup
```bash
# Linux / macOS
bash scripts/setup.sh            # or: bash scripts/setup.sh python3.11
source .venv/bin/activate
```
```powershell
# Windows PowerShell
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1 -Python "py -3.11"
.\.venv\Scripts\Activate.ps1
```
Manual:
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install --upgrade pip wheel
pip install -r requirements.txt && pip check
python scripts/verify_environment.py
pytest tests/test_environment.py -v
```

## 17. How to Run the Project
*Available after Phase 8:* `streamlit run application/app.py`

## 18. Limitations
Compression, low resolution, lighting, occlusion, and unseen manipulation methods can degrade accuracy. Models often generalize poorly across datasets. Outputs are probabilistic estimates. Full discussion in `LIMITATIONS.md` (Phase 10).

## 19. Future Enhancements
Multi-face track selection, audio-visual analysis, frequency-domain features, attention/transformer temporal models, explainability maps.

## 20. Project Structure
```
Deepfake-Video-Detection/
├── application/      Streamlit app, prediction engine, report generator, pages/
├── preprocessing/    video_processor, frame_extractor, face_detector, sequence_builder
├── models/           cnn_feature_extractor, cnn_lstm, saved/
├── training/         dataset_loader, train, validate, evaluate
├── utils/            config loader and shared helpers
├── dataset/          real/, fake/, processed/ (git-ignored contents)
├── outputs/          graphs/, reports/, training_history/, history/
├── scripts/          setup.sh, setup.ps1, verify_environment.py
├── tests/
├── config.yaml
├── requirements.txt
├── SECURITY_AND_PRIVACY.md
└── DEVELOPMENT_PLAN.md
```
