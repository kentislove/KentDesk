# KentDesk — 視窗電腦專屬遠端工具（雲端自動編譯專案）

本儲存庫為 **KentDesk** 的專屬雲端編譯工廠，專注於編譯 **微軟視窗 64 位元專用、具備最高系統許可權、雙邊共看螢幕、無限時使用** 之純原生專屬品牌執行檔與安裝包。

## 專案特色

- **從裡到外徹底命名為 KentDesk**：執行檔名稱（`KentDesk.exe`）、微軟系統最高權限背景服務名稱（`KentDesk`）、安裝路徑（`C:\Program Files\KentDesk`）、視窗標題、系統匣與專屬幾何圖示皆完全重塑，無雙層外殼感。
- **不佔用本機硬碟空間**：全程於雲端自動化編譯工廠（`GitHub Actions`）完成建置，每次觸發會同時產出：
  1. `KentDesk-1.5.5-x86_64.exe`（單一執行檔，可免安裝直連或一鍵安裝成最高權限服務）
  2. `KentDesk-1.5.5-x86_64.msi`（微軟標準系統安裝包，適合固定維護電腦靜默安裝）
- **支援隨時焊入私人總機**：手動觸發雲端編譯時，可自由填入日後架設的私人總機網址與公開加密金鑰，免修改任何程式碼。

## 目錄結構

- `.github/workflows/build-kentdesk.yml`：視窗 64 位元專用雲端自動編譯流程。
- `branding/apply_kentdesk_branding.py`：自動品牌更名、圖示替換與選填總機寫入腳本。
- `branding/generate_icons.py`：專屬多解析度圖示生成工具。
- `branding/icons/`：`KentDesk` 專屬向量與多尺寸圖示組。
