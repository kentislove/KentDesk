# 版權與開源授權聲明文件（NOTICE）

## 1. 軟體來源與原始著作權歸屬

本軟體 **KentDesk** 係基於開放原始碼專案 **RustDesk（版本 1.5.5）** 修改與重新編譯而成之衍生作品。

- **原始專案名稱**：RustDesk
- **原始專案官方網站／原始碼**：https://github.com/rustdesk/rustdesk
- **原始著作權人**：Copyright (c) Purslane Tech Pte. Ltd. and RustDesk Contributors. All rights reserved under AGPL-3.0.
- **非官方聲明**：KentDesk 為獨立改製與編譯之版本，並非由 RustDesk 官方團隊製作、授權、認證或背書。

---

## 2. 開源授權條款

本軟體（包含執行檔、安裝封包與改製補丁）完全依據 **GNU Affero General Public License v3.0（AGPL-3.0，自由軟體網路公眾授權條款第三版）** 授權散佈。

- 完整英文授權條款全文隨附於同目錄之 `LICENSE` 檔案中，亦可於此查閱：https://www.gnu.org/licenses/agpl-3.0.html
- 本軟體以「現狀（AS IS）」提供，不附帶任何明示或默示之擔保。

---

## 3. 完整對應原始碼取得方式

依據 AGPL-3.0 授權條款（包含第 13 條網路互動規定），凡取得本軟體編譯成品或透過網路與本軟體互動之使用者，均有權免費取得本軟體之完整對應原始碼：

1. **本專案（KentDesk）公開原始碼、改製補丁與雲端建置腳本**：
   https://github.com/kentislove/KentDesk
2. **上游基礎開源原始碼（RustDesk v1.5.5）**：
   https://github.com/rustdesk/rustdesk/tree/1.5.5

---

## 4. 本專案針對上游原始碼所做之修改摘要

- 應用程式識別名稱、視窗標題、預設安裝目錄與微軟視窗系統背景服務名稱更名為 `KentDesk`（詳見 `branding/apply_kentdesk_branding.py`）。
- 替換微軟視窗應用程式圖示、系統匣圖示與介面向量標誌。
- 建置環境精簡為微軟視窗 64 位元專用，並將本聲明文件與 `LICENSE` 授權全文一併納入安裝包與交付封包中。
