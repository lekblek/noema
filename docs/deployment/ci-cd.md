# CI/CD (GitHub Actions)

## 1. Pipelines prévues (`.github/workflows/`)

1. **`backend-ci.yml`** (déclenché sur `backend/**`, `tools/publisher/**`) :
   - Setup Python + `uv sync --frozen`
   - `uv run ruff check .` & `uv run ruff format --check .`
   - `uv run pyright`
   - `uv run pytest` (incluant FFmpeg/FFprobe dans le runner)
2. **`mobile-ci.yml`** (déclenché sur `mobile/**`) :
   - Setup Flutter `3.50.1`
   - `flutter pub get`
   - `dart format --output=none --set-exit-if-changed .`
   - `flutter analyze`
   - `flutter test`
   - Build vérification Android (`flutter build apk --debug` ou `--release` avec signature test)
3. **`deploy-cloud.yml`** (manuel / tag ou branche `main` après validation) :
   - Build image Docker → push Artifact Registry → déploiement Cloud Run via Workload Identity Federation (zéro clé JSON statique dans GitHub Secrets).
4. **`mobile-distribute.yml`** (tag `v*` / manuel) :
   - Build APK/AAB signé → upload Firebase App Distribution (staging) ; build iOS sur runner `macos-latest`.
