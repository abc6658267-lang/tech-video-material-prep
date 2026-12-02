# AI 实操技巧系列 · 代码动画模板

第 1 期《别让AI太冗杂而变笨，给你的上下文减负》v3 的完整引擎，下期从这里复制开始。

## 目录
- `engine/index.html` — 暖米色无限画布 + 2.5D 道路镜头引擎（`render(t)`），含全部组件和第 1 期分镜，换期时替换场景段即可
- `engine/cap.mjs` — puppeteer-core 截帧：`node cap.mjs stills 12.5,30 outdir` / `node cap.mjs ev events.json` / `SETTLE=40 node cap.mjs frames 起 止 frames`（需本地 http 服务，端口见文件）
- `engine/sfx3.py` + `lemo_sfx.py` — 按 events.json 生成程序化拟音 sfx.wav
- `engine/assets/` — 抠好的道具（G*）、插画（F*）、Fluent Emoji 3D、章鱼姿势（第 1 期吉祥物，下期换金毛犬）
- `engine/fonts/` — 得意黑 Smiley Sans
- `voice/` — MiniMax 配音、字幕对齐、英文字幕脚本（key 从 ~/.secrets/minimax_key 读取，不入库）

## 授权
Smiley Sans（OFL）、Fluent UI Emoji（MIT）、lemo-opuscar sfx（MIT），许可证文件已附。
