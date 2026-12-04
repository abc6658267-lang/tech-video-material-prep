# engine_v3（ep03 起）

- 页面 = head.part + helpers2.part + scenes_a.part + scenes_b.part + scenes_c.part 依次拼成 index.html
- head.part：引擎核心，含从 Table-VideoSOP（duoduoler-ops/Table-VideoSOP，MIT）移植的运动模块 MK（镜头曲线、按职责缓动、press / dampedStep / sway / shake / 动作包络 / 落体），落地挤压回弹、hit(p,t,kind) 受力反应、镜头停稳后的缓慢推移；地面为赛马场（每期按场景改 drawGround）
- scenes_a.part：组件（P 道具、MV 抠像动作视频序列、CLIPF / CLIPW 场景视频、SHOT 截图窗、FILE、BAR、CHECK 等）
- scenes_b.part：ep03 分镜时间轴（按 lines.js 的配音时间）
- scenes_c.part：render 循环（squash、react、字幕）
- vkey.py：Muse 绿底视频抠像为 RGBA WebP 序列（自动识别底色、去背景色、去溢色、统一裁切）
- key.py：Gemini 绿底图片抠像
- cap.mjs：逐帧截图，等待动作序列解码（window.PEND）
- voice/：配音脚本（语速 1.1）
- 出片前用 Table-VideoSOP 的 scripts/stillness.mjs 做静止检查
