# Security and Privacy

- **No permanent storage of uploads.** Videos are written to `tmp_uploads/` only for the duration of one analysis and then deleted (`app.save_uploaded_videos: false`).
- **History stores metadata only:** filename, timestamp, predicted label, confidence, status. A *Clear History* action is provided (Phase 8).
- **No public exposure.** The app binds to localhost by default. If deployed, use HTTPS and authentication.
- **Input validation:** extension, size (`video.max_file_size_mb`), duration, and decodability are checked before processing.
- **Datasets:** FaceForensics++, Celeb-DF, DFDC have their own licenses and privacy terms. Never commit or redistribute them (`.gitignore` excludes video files and dataset contents).
- **Responsible use:** results are probabilistic and must not be the sole basis for accusations or legal/disciplinary decisions.
