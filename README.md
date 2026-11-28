# 台指 15 分 K 槓桿挑戰

用台指期 2001 年至今（25 年）的日盤 15 分 K 做的 30 秒交易小遊戲。

## 玩法

- 開局隨機挑 2001 年至今的某個時間點，主圖先給 60 根 K 棒參考；開局不會自己跑
- 右側是操作方塊，**按住**才會跑（第一次按住就是開始），放手暫停
  - 上下＝倉位：最上 Max 多 17、最下 Max 空 17，中線是空手
  - 左右＝速度：左慢右快（0.25x ～ 4x，中間偏左那條線是 1x）
- 鍵盤：按住空白鍵跑，↑↓ 調倉位，←→ 調速度
- 每局 240 根 15 分 K（12 個交易日），1x 速度按住約 30 秒跑完
- 主圖下方：大盤走勢（開局前一個月到結束，只畫到當下）、權益走勢
- 遊戲中只顯示「第幾天＋時間」，實際日期結束才揭曉
- 權益歸零就爆倉，之後行情自動 8 倍速跑完

## 計算方式

調整倉位的當下，用「目標槓桿 × 權益 ÷ 現價」換算成固定口數，之後權益隨價格線性變動（跟真的期貨部位一樣），所以實際槓桿會隨行情漂移，頂部的「實際」就是當下真實槓桿。每根 K 棒內部依 開→低→高→收（紅 K）或 開→高→低→收（黑 K）走，跳空與隔夜缺口也會照當下部位計算。不計手續費、滑價與轉倉價差。

## 資料

來源是 GitHub 上的 [jason43314-crypto/taiwan-futures-1min-ohlc](https://github.com/jason43314-crypto/taiwan-futures-1min-ohlc)（大台指期 TXFR1 連續月 1 分 K），`build_data.py` 只取日盤 08:45～13:45，合成 15 分 K（一天 20 根），每年一個檔：`data/2001.json` … `data/2026.json`，`data/index.json` 列出年份。遊戲每局只載入選中年份和前後各一年（每年約 240KB）。

- 重建全部：`python build_data.py`（約一兩分鐘）
- 只重建某幾年：`python build_data.py 2026`
- `.github/workflows/update-data.yml` 每週一自動重建今年的檔案並 commit。第一次需要到 repo 的 Settings → Actions → General → Workflow permissions 打開 `Read and write permissions`

## 放上 GitHub Pages

1. 把這個資料夾推成一個 GitHub repo
2. Settings → Pages → Source 選 `Deploy from a branch`，branch 選 `main`、資料夾 `/ (root)`
3. 幾分鐘後就能在 `https://<帳號>.github.io/<repo>/` 玩

本機測試要用網頁伺服器開（例如 `python -m http.server`），直接雙擊 index.html 會讀不到資料。

## 可調參數

`index.html` 最上面的常數：`MAX_LEV`、`GAME_BARS`、`GAME_SECONDS`、`HISTORY_BARS`、`CONTEXT_DAYS`、`START_EQUITY`、`AFTER_SPEED`、`SPEED_MIN`、`SPEED_MAX`。
