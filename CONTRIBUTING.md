# 貢獻指南 / Contributing

1. Fork 後開分支，改動保持小而聚焦。
2. 送出前跑：`python -m compileall -q vocalforge_ktv_studio.py services` 與 `python -m pytest tests -q`。
3. Subprocess 一律 list 形式，禁止 `shell=True`；下載一律 HTTPS 並驗證 TLS，不得停用憑證驗證。
4. 不要提交 runtime 目錄（`runtime_python/`、`engine_ffmpeg/`、`ai_libraries*/`、`ai_models/`、`output/`）或任何憑證。
