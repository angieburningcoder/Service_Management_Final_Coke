# 服務藍圖（筱于 C 段）火柴人素材
Canva 主檔 DAHbtg5K-nE 新版 S1 雙迴圈藍圖用的透明 PNG（400×500），配色同可樂簡報。
- c_walker.png：顧客邊走邊用 App 集章（留客迴圈）
- c_restocker.png：補貨人員推推車（補貨迴圈）
產生方式：`python3 draw.py .`

## Storyboard 六格（sb_1–6.png，300×250）
① 走路集章 ② 15 章換 1 瓶 ③ Pass 拉回機台 ④ 機台回傳資料 ⑤ AI 配貨排路線 ⑥ 人員補貨。`python3 storyboard.py .`

## Pixel storyboard (px_1–px_6.png)
`pixel.py` — 60×50 pixel grid, ink outline, scaled ×5 (nearest) to 300×250 transparent PNG. Same six steps as sb_1–6, pixel-art style for p19.
