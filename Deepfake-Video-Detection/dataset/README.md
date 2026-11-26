# Dataset Guide (summary)

Nothing is downloaded automatically. Obtain data yourself under each dataset's terms:

| Dataset | Source |
|---|---|
| FaceForensics++ | https://github.com/ondyari/FaceForensics (access form required) |
| Celeb-DF | https://github.com/yuezunli/celeb-deepfakeforensics |
| DFDC | https://www.kaggle.com/c/deepfake-detection-challenge (Kaggle account, very large) |

Place videos as:
```
dataset/real/<video files>
dataset/fake/<video files>
```
Rules: split by **source video / identity** (never by frame); keep test data independent; check free disk space first; record source and license of everything you add.
The leakage-safe loader is implemented in Phase 5.
