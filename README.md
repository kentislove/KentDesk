# KentDesk — 視窗電腦專屬遠端工具（開源合規版）

**KentDesk** 是一套專注於 **微軟視窗 64 位元環境** 之遠端桌面工具，基於知名開源專案 **RustDesk（版本 1.5.5）** 依據 **GNU Affero General Public License v3.0（自由軟體網路公眾授權條款第三版）** 改製並透過雲端自動化建置。

---

## ⚖️ 版權歸屬與開源授權聲明（重要合規資訊）

1. **原始著作權與授權條款**：
   - 本專案係衍生自開放原始碼專案 **[RustDesk](https://github.com/rustdesk/rustdesk)**（原著作權歸屬於 **Purslane Tech Pte. Ltd.** 及 RustDesk 全體開源貢獻者所有）。
   - 本專案全體改製內容、品牌補丁腳本與編譯產出之執行檔／安裝包，**一律延續並遵守 GNU Affero General Public License v3.0（AGPL-3.0）授權條款**。完整授權全文請參閱本儲存庫之 [`LICENSE`](./LICENSE) 以及 [`NOTICE.md`](./NOTICE.md)／[`版權與開源授權聲明.txt`](./版權與開源授權聲明.txt)。
2. **非官方獨立改製聲明**：
   - 本專案為獨立維護之個人／企業內部開源改製版本，**與 RustDesk 官方團隊無隸屬關係，亦未獲 RustDesk 官方背書、認證或商業擔保**。
3. **本專案對上游原始碼之完整修改紀錄**：
   - 依授權條款要求，本專案明確揭露針對上游 `rustdesk/rustdesk`（標籤 `1.5.5`）所做的全部修改（完整修改程式公開於 [`branding/apply_kentdesk_branding.py`](./branding/apply_kentdesk_branding.py)）：
     1. 將應用程式名稱、視窗標題、微軟系統最高權限背景服務名稱與預設安裝路徑更名為 `KentDesk`。
     2. 替換微軟視窗應用程式圖示、系統匣圖示與介面向量標誌為 `KentDesk` 專屬圖示組。
     3. 簡化雲端自動化建置流程，專注編譯微軟視窗 64 位元執行檔（`.exe`）與微軟標準系統安裝包（`.msi`），並於封包內隨附完整 `LICENSE` 與 `版權與開源授權聲明.txt`。
     4. 支援於建置階段透過安全環境輸入參數填入使用者自行架設之開源總機位址與公開金鑰（公開儲存庫內不保存任何私人機密金鑰）。
4. **完整對應原始碼取得方式**：
   - 任何取得本軟體編譯成品或透過網路與本軟體互動之使用者，均可免費於下列公開位置取得完整對應原始碼：
     - 本專案改製補丁、圖示資源與完整建置流程：https://github.com/kentislove/KentDesk
     - 上游基礎原始碼（版本 `1.5.5`）：https://github.com/rustdesk/rustdesk/tree/1.5.5
5. **連線總機使用原則**：
   - 正式商業用途與長期客戶維護，請務必搭配**自行架設之開源總機**使用，切勿以自有改製品牌長期占用上游官方免費測試用公用伺服器。

---

## 📦 專案目錄結構

- [`.github/workflows/build-kentdesk.yml`](./.github/workflows/build-kentdesk.yml)：微軟視窗 64 位元專用雲端自動編譯流程（自動隨附授權與聲明檔至封包與發行版）。
- [`branding/apply_kentdesk_branding.py`](./branding/apply_kentdesk_branding.py)：自動化品牌更名與圖示替換補丁腳本。
- [`branding/generate_icons.py`](./branding/generate_icons.py)：多解析度圖示生成工具。
- [`branding/icons/`](./branding/icons/)：`KentDesk` 專屬向量與多尺寸視窗圖示組。
- [`LICENSE`](./LICENSE)：GNU Affero General Public License v3.0 完整英文授權條款全文。
- [`NOTICE.md`](./NOTICE.md) / [`版權與開源授權聲明.txt`](./版權與開源授權聲明.txt)：中文版權歸屬、修改項目與原始碼取得聲明書。

---

## 🚀 雲端編譯產出物（全部附帶完整開源授權與聲明書）

每次雲端編譯完成後，將於本儲存庫的「[發行版本區（Releases）](https://github.com/kentislove/KentDesk/releases)」自動發佈：
1. `KentDesk-1.5.5-x86_64.exe`：單一執行檔（開箱即用，內含授權聲明檔案）。
2. `KentDesk-1.5.5-x86_64.msi`：微軟標準系統安裝包（安裝後自動註冊名為 `KentDesk` 之最高權限背景服務，並將 `LICENSE` 與 `版權與開源授權聲明.txt` 一併安裝至程式目錄）。
3. `KentDesk-1.5.5-x86_64-合規完整發送包.zip`：一次打包執行檔、安裝包、`LICENSE` 與 `版權與開源授權聲明.txt`，方便合規交付給客戶使用。
