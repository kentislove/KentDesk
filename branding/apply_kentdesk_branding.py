#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KentDesk 專屬品牌自動補丁腳本（於 GitHub 雲端編譯流程自動執行）
功能：
  1. 修改底層核心全域應用程式名稱（APP_NAME -> KentDesk），讓系統服務名稱、
     視窗標題、系統匣、設定資料夾與安裝目錄全部原生更名為 KentDesk。
  2. 修改視窗編譯目標執行檔名稱（CMakeLists.txt -> KentDesk.exe）與
     微軟檔案內容中繼資料（Runner.rc -> KentDesk Remote Desktop）。
  3. 替換所有視窗圖示與介面向量標誌為 KentDesk 專屬圖示組。
  4. 若有傳入自訂私人總機位址與公開金鑰，同步寫入預設連線總機設定。
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def 替換檔案文字(檔案路徑: Path, 規則清單: list[tuple[str, str]], 必須命中: bool = True):
    if not 檔案路徑.is_file():
        if 必須命中:
            raise FileNotFoundError(f"找不到預期檔案：{檔案路徑}")
        print(f"[略過] 檔案不存在：{檔案路徑}")
        return

    原始 = 檔案路徑.read_text(encoding="utf-8")
    目前 = 原始
    總次數 = 0
    for 樣式, 新字 in 規則清單:
        目前, 次數 = re.subn(樣式, 新字, 目前, flags=re.MULTILINE)
        總次數 += 次數

    if 總次數 == 0 and 必須命中:
        raise RuntimeError(f"在 {檔案路徑} 中找不到任何可替換的品牌欄位！")

    檔案路徑.write_text(目前, encoding="utf-8")
    print(f"[完成] {檔案路徑}（套用 {總次數} 處品牌更新）")


def 主程式():
    parser = argparse.ArgumentParser(description="套用 KentDesk 品牌補丁至開源原始碼樹")
    parser.add_argument("--src", required=True, help="上游開源原始碼根目錄")
    parser.add_argument("--brand-dir", required=True, help="KentDesk 品牌資源目錄")
    parser.add_argument("--app-name", default="KentDesk", help="專屬應用程式名稱")
    parser.add_argument("--custom-server", default="", help="選填：寫死的私人總機網址或門牌")
    parser.add_argument("--custom-key", default="", help="選填：寫死的私人總機公開金鑰")
    args = parser.parse_args()

    src = Path(args.src).resolve()
    brand_dir = Path(args.brand_dir).resolve()
    icons_dir = brand_dir / "icons"
    app_name = args.app_name.strip() or "KentDesk"
    custom_server = args.custom_server.strip()
    custom_key = args.custom_key.strip()

    print(f"=== 開始套用品牌補丁：{app_name} ===")

    # 1. 修改 libs/hbb_common/src/config.rs 內的 APP_NAME（及選填預設總機與金鑰）
    config_rs = src / "libs" / "hbb_common" / "src" / "config.rs"
    config_rules = [
        (
            r'pub static ref APP_NAME:\s*RwLock<String>\s*=\s*RwLock::new\("RustDesk"\.to_owned\(\)\);',
            f'pub static ref APP_NAME: RwLock<String> = RwLock::new("{app_name}".to_owned());',
        )
    ]
    if custom_server:
        config_rules.append(
            (
                r'pub const RENDEZVOUS_SERVERS:\s*&\[&str\]\s*=\s*&\[[^\]]+\];',
                f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{custom_server}"];',
            )
        )
    if custom_key:
        config_rules.append(
            (
                r'pub const RS_PUB_KEY:\s*&str\s*=\s*"[^"]+";',
                f'pub const RS_PUB_KEY: &str = "{custom_key}";',
            )
        )
    替換檔案文字(config_rs, config_rules, 必須命中=True)

    # 1.5 若已內建專屬私人總機，將 src/common.rs 的 using_public_server() 改為永遠回傳 false
    #     效果：1) 徹底隱藏底部「若你需要更快的連線速度，你可以選擇自行建立伺服器」提示文字
    #           2) 加速 DDNS 換號後重連速度，並解除公服自訂畫質上限
    if custom_server:
        common_rs = src / "src" / "common.rs"
        替換檔案文字(
            common_rs,
            [
                (
                    r'pub fn using_public_server\(\) -> bool \{\s*crate::get_custom_rendezvous_server\(get_option\("custom-rendezvous-server"\)\)\.is_empty\(\)\s*\}',
                    'pub fn using_public_server() -> bool {\n    false\n}',
                )
            ],
            必須命中=True,
        )

    # 2. 修改 flutter/windows/CMakeLists.txt（產出 KentDesk.exe）
    cmake_file = src / "flutter" / "windows" / "CMakeLists.txt"
    替換檔案文字(
        cmake_file,
        [(r'set\(BINARY_NAME\s+"rustdesk"\)', f'set(BINARY_NAME "{app_name}")')],
        必須命中=True,
    )

    # 3. 修改 flutter/windows/runner/Runner.rc（視窗檔案內容與產品名稱）
    runner_rc = src / "flutter" / "windows" / "runner" / "Runner.rc"
    替換檔案文字(
        runner_rc,
        [
            (r'VALUE "FileDescription",\s*"RustDesk Remote Desktop"', f'VALUE "FileDescription", "{app_name} Remote Desktop"'),
            (r'VALUE "InternalName",\s*"rustdesk"', f'VALUE "InternalName", "{app_name}"'),
            (r'VALUE "OriginalFilename",\s*"rustdesk\.exe"', f'VALUE "OriginalFilename", "{app_name}.exe"'),
            (r'VALUE "ProductName",\s*"RustDesk"', f'VALUE "ProductName", "{app_name}"'),
        ],
        必須命中=True,
    )

    # 4. 修改 flutter/windows/runner/main.cpp 預設備援視窗名稱
    main_cpp = src / "flutter" / "windows" / "runner" / "main.cpp"
    替換檔案文字(
        main_cpp,
        [(r'std::wstring app_name = L"RustDesk";', f'std::wstring app_name = L"{app_name}";')],
        必須命中=True,
    )

    # 4.5 修改 macOS 應用程式名稱（AppInfo.xcconfig 與 build.py 的 .app 路徑）
    mac_xcconfig = src / "flutter" / "macos" / "Runner" / "Configs" / "AppInfo.xcconfig"
    替換檔案文字(
        mac_xcconfig,
        [(r'^PRODUCT_NAME\s*=\s*RustDesk\s*$', f'PRODUCT_NAME = {app_name}')],
        必須命中=False,
    )
    build_py = src / "build.py"
    替換檔案文字(
        build_py,
        [
            (r'RustDesk\.app', f'{app_name}.app'),
            (r'RustDesk Installer', f'{app_name} Installer'),
        ],
        必須命中=False,
    )

    # 5. 替換所有視窗與介面圖示
    圖示對應 = [
        (icons_dir / "icon.ico", src / "flutter" / "windows" / "runner" / "resources" / "app_icon.ico"),
        (icons_dir / "icon.ico", src / "res" / "icon.ico"),
        (icons_dir / "icon.ico", src / "res" / "tray-icon.ico"),
        (icons_dir / "icon.png", src / "res" / "icon.png"),
        (icons_dir / "32x32.png", src / "res" / "32x32.png"),
        (icons_dir / "64x64.png", src / "res" / "64x64.png"),
        (icons_dir / "128x128.png", src / "res" / "128x128.png"),
        (icons_dir / "128x128@2x.png", src / "res" / "128x128@2x.png"),
        (icons_dir / "icon.svg", src / "flutter" / "assets" / "icon.svg"),
    ]
    for 來源, 目標 in 圖示對應:
        if 來源.is_file() and 目標.parent.is_dir():
            shutil.copy2(來源, 目標)
            print(f"[圖示] 已替換 {目標.relative_to(src)}")

    print(f"=== {app_name} 品牌補丁全部套用成功！ ===")


if __name__ == "__main__":
    主程式()
