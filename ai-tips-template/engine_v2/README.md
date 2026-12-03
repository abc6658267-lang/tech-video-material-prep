# 引擎 v2（第 2 期起用这个）

在 v1（../engine）基础上：只要中文字幕且字号加大；新增 3D 翻转、iris、zoom 入场，粒子 BURST、纸片 FLUTTER、光扫 SWEEP、数字滚动 ROLL/NUM、划线 STRIKE、荧光笔高亮、录屏帧序列 REC、截图窗口 SHOT、镜头震动 shake、远景景深。
- `head.part` 引擎 + `scenes.part` 分镜，拼成 index.html
- `key_green.py` 绿幕抠图（连通域 + 内部绿洞 + 去溢色）
- `voice/proc.py` 人声处理链（先 −12 dB 防削波再 EQ）
- 混音：音效 +4 dB、人声侧链轻压，整体 −11 LUFS（音效与人声同级）
素材（道具、录屏帧）不入库，按每期包重新生成。
