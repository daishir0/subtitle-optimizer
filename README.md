# subtitle-optimizer

## Overview
A tool to download YouTube videos, optimize subtitles, and burn them into videos with customizable styling.

**Key Features:**
- Download YouTube videos and subtitles using yt-dlp
- Optimize subtitles by splitting at punctuation marks
- Eliminate overlapping subtitle display
- Burn subtitles into videos with configurable position and style
- Multiple preset styles (YouTube-style, variety show, etc.)

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/daishir0/subtitle-optimizer
cd subtitle-optimizer
```

### 2. Download yt-dlp.exe (Windows)
```powershell
Invoke-WebRequest -Uri "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe" -OutFile "yt-dlp.exe"
```

### 3. Install ffmpeg
Make sure ffmpeg is installed and accessible in your PATH.
- Download from: https://ffmpeg.org/download.html
- Or use package manager: `choco install ffmpeg` (Windows with Chocolatey)

### 4. Verify Python installation
Python 3.x is required. No additional Python packages needed (uses standard library only).

```bash
python --version
```

## Usage

### Quick Start (3 Steps)

#### 1. Download YouTube video and subtitles
```cmd
REM Download video (MP4 format)
yt-dlp.exe -o original_video.mp4 [YouTube-URL]

REM Download subtitles (Japanese, SRT format)
yt-dlp.exe --write-auto-sub --sub-lang ja --skip-download --sub-format srt -o subtitle [YouTube-URL]
```

#### 2. Optimize subtitles
```cmd
python subtitle_optimizer.py subtitle.ja.srt subtitle_optimized.srt
```

This automatically:
- Splits subtitles at punctuation marks
- Eliminates overlapping display
- Adjusts timing accurately

#### 3. Burn subtitles into video
```cmd
python subtitle_burn_with_config.py original_video.mp4 subtitle_optimized.srt final_video.mp4
```

Done! The subtitles are burned into `final_video.mp4`.

### Adjust Subtitle Position

Edit `subtitle_config.json`:

```json
"default": {
  "margin_v": 20,  // Distance from bottom (pixels)
  "font_size": 28  // Font size
}
```

**Position guide:**
- `margin_v: 20` → Bottom
- `margin_v: 60` → Standard position
- `margin_v: 100` → Upper position

### Use Preset Styles

```cmd
python subtitle_burn_with_config.py original_video.mp4 subtitle_optimized.srt final_video.mp4 [style-name]
```

**Available styles:**
- `default` - YouTube-style (bottom)
- `middle` - Middle position
- `large` - Large font
- `variety` - Variety show style (yellow text)

### Advanced Options

#### Optimize with custom max duration
```cmd
python subtitle_optimizer.py subtitle.ja.srt subtitle_optimized.srt 7.0
```
Default is 5.0 seconds.

#### Download specific quality
```cmd
REM Best quality
yt-dlp.exe -f "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]" --merge-output-format mp4 -o original_video.mp4 [URL]

REM 720p
yt-dlp.exe -f "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]" --merge-output-format mp4 -o original_video.mp4 [URL]
```

#### Download only first 30 seconds (for testing)
```cmd
yt-dlp.exe --download-sections "*0:00:00-0:00:30" -o test_video.mp4 [URL]
```

## Notes

- **yt-dlp.exe**: Included in `.gitignore`. Users must download it separately.
- **Video/subtitle files**: Not tracked by git (see `.gitignore`).
- **Processing time**: Approximately 4 minutes for a 21-minute video.
- **Audio**: Audio is copied without re-encoding for faster processing.
- **Auto-generated subtitles**: Required for download. If not available, use `--write-sub` for manual subtitles.
- **System requirements**: Windows 10/11, Python 3.x, ffmpeg
- **Solved issues**:
  - ✅ Timing delays → Fixed
  - ✅ Overlapping subtitles → Auto-resolved
  - ✅ Position adjustment → Configurable
  - ✅ Unnatural breaks → Split at punctuation

## License
This project is licensed under the MIT License - see the LICENSE file for details.

---

# subtitle-optimizer

## 概要
YouTube動画をダウンロードし、字幕を最適化して見やすく焼き込むツールです。

**主な機能:**
- yt-dlpを使用したYouTube動画・字幕のダウンロード
- 句読点で字幕を適切に区切る最適化機能
- 字幕の重複表示を自動解消
- 設定可能な位置・スタイルで動画に字幕を焼き込み
- 複数のプリセットスタイル（YouTube風、バラエティ風など）

## インストール方法

### 1. リポジトリをクローン
```bash
git clone https://github.com/daishir0/subtitle-optimizer
cd subtitle-optimizer
```

### 2. yt-dlp.exeをダウンロード（Windows）
```powershell
Invoke-WebRequest -Uri "https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp.exe" -OutFile "yt-dlp.exe"
```

### 3. ffmpegをインストール
ffmpegがPATHに通っていることを確認してください。
- ダウンロード: https://ffmpeg.org/download.html
- またはパッケージマネージャー: `choco install ffmpeg` (ChocolateyがインストールされたWindows)

### 4. Pythonのバージョンを確認
Python 3.x が必要です。追加のPythonパッケージは不要です（標準ライブラリのみ使用）。

```bash
python --version
```

## 使い方

### クイックスタート（3ステップ）

#### 1. YouTube動画と字幕をダウンロード
```cmd
REM 動画をダウンロード（MP4形式）
yt-dlp.exe -o original_video.mp4 [YouTubeのURL]

REM 字幕をダウンロード（日本語、SRT形式）
yt-dlp.exe --write-auto-sub --sub-lang ja --skip-download --sub-format srt -o subtitle [YouTubeのURL]
```

#### 2. 字幕を最適化
```cmd
python subtitle_optimizer.py subtitle.ja.srt subtitle_optimized.srt
```

これで以下を自動処理：
- 句読点で適切に区切る
- 重複表示を解消
- タイミングを正確に調整

#### 3. 動画に字幕を焼き込む
```cmd
python subtitle_burn_with_config.py original_video.mp4 subtitle_optimized.srt final_video.mp4
```

完成！`final_video.mp4`に字幕が焼き込まれます。

### 字幕の表示位置を調整する

`subtitle_config.json`を編集：

```json
"default": {
  "margin_v": 20,  // 画面下からの余白（ピクセル）
  "font_size": 28  // フォントサイズ
}
```

**表示位置の目安:**
- `margin_v: 20` → 最下部
- `margin_v: 60` → 標準的な位置
- `margin_v: 100` → やや上

### プリセットスタイルを使う

```cmd
python subtitle_burn_with_config.py original_video.mp4 subtitle_optimized.srt final_video.mp4 [スタイル名]
```

**利用可能なスタイル:**
- `default` - YouTube風（最下部）
- `middle` - 中間位置
- `large` - 大きめフォント
- `variety` - バラエティ風（黄色）

### 詳細オプション

#### 最大表示時間を指定して最適化
```cmd
python subtitle_optimizer.py subtitle.ja.srt subtitle_optimized.srt 7.0
```
デフォルトは5.0秒です。

#### 画質を指定してダウンロード
```cmd
REM 最高画質
yt-dlp.exe -f "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]" --merge-output-format mp4 -o original_video.mp4 [URL]

REM 720p指定
yt-dlp.exe -f "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]" --merge-output-format mp4 -o original_video.mp4 [URL]
```

#### 最初の30秒だけダウンロード（テスト用）
```cmd
yt-dlp.exe --download-sections "*0:00:00-0:00:30" -o test_video.mp4 [URL]
```

## 注意点

- **yt-dlp.exe**: `.gitignore`に含まれています。ユーザーが各自ダウンロードする必要があります。
- **動画・字幕ファイル**: gitで追跡されません（`.gitignore`参照）。
- **処理時間**: 21分の動画で約4分かかります。
- **音声**: 音声は再エンコードせずコピーするため高速です。
- **自動生成字幕**: ダウンロードには自動生成字幕が必要です。ない場合は`--write-sub`で手動字幕を試してください。
- **システム要件**: Windows 10/11, Python 3.x, ffmpeg
- **解決済みの問題**:
  - ✅ タイミングのズレ → 修正済み
  - ✅ 字幕の重複表示 → 自動解消
  - ✅ 表示位置の変動 → 設定で調整可能
  - ✅ 不自然な区切り → 句読点で区切るように改善

## ライセンス
このプロジェクトはMITライセンスの下でライセンスされています。詳細はLICENSEファイルを参照してください。
