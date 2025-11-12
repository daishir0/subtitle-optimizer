# Subtitle Style Configuration Guide

## Overview

You can freely adjust subtitle position and style by editing `subtitle_config.json`.

## File Structure

- **subtitle_config.json**: Subtitle style configuration file
- **subtitle_burn_with_config.py**: Subtitle burning program using configuration file

## Usage

### 1. Basic Usage

```bash
python subtitle_burn_with_config.py <video-file> <subtitle-file> <output-file> [style-name]
```

**Examples:**
```bash
# Default style (YouTube-style)
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4

# Bottom position style
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4 bottom

# Large font
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4 large
```

### 2. Editing Configuration File

You can customize existing styles by editing `subtitle_config.json`.

#### Key Parameters

| Parameter | Description | Recommended Value |
|-----------|-------------|-------------------|
| **margin_v** | Distance from bottom (pixels) | 20-80 |
| font_size | Font size (points) | 24-36 |
| font_name | Font name | "Yu Gothic UI" |
| primary_colour | Text color (ABGR format) | &H00FFFFFF (white) |
| back_colour | Background color (ABGR format) | &H80000000 (semi-transparent black) |
| border_style | Border style | 1=outline only, 4=background box |
| outline | Border thickness | 1-3 |
| shadow | Shadow presence | 0=none, 1=yes |

#### margin_v Adjustment Examples

```json
"margin_v": 20   // Bottom (close to screen edge)
"margin_v": 60   // Default (moderate margin)
"margin_v": 100  // Middle (slightly upper)
```

## Preset Styles

### default
- YouTube standard style
- Position: 60px from bottom
- Semi-transparent black background

### bottom
- Positioned at bottom of screen
- Position: 20px from bottom
- Semi-transparent black background

### middle
- Positioned slightly upper on screen
- Position: 100px from bottom
- Semi-transparent black background

### large
- Larger font size
- Size: 36pt
- Position: 40px from bottom

### variety
- Variety show style
- Yellow text
- Thick outline
- No background

## Adding Custom Styles

You can add new styles to the `styles` section in `subtitle_config.json`:

```json
"my_custom": {
  "name": "My Custom Style",
  "margin_v": 30,
  "font_size": 32,
  "font_name": "Yu Gothic UI",
  "primary_colour": "&H00FFFFFF",
  "back_colour": "&H80000000",
  "border_style": 4,
  "outline": 2,
  "shadow": 0
}
```

Usage:
```bash
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4 my_custom
```

## Color Specification (ABGR Format)

Colors are specified in hexadecimal ABGR format:

| Color | ABGR Format |
|-------|-------------|
| White | &H00FFFFFF |
| Black | &H00000000 |
| Red | &H000000FF |
| Green | &H0000FF00 |
| Blue | &H00FF0000 |
| Yellow | &H0000FFFF |
| Semi-transparent black | &H80000000 |

Transparency is specified by the first 2 digits:
- 00 = Opaque
- 80 = Semi-transparent
- FF = Fully transparent

## Troubleshooting

### Subtitles are not visible
- The `margin_v` value may be too large. Adjust within the range of 20-80.

### Subtitles go off-screen
- The `margin_v` value may be too small. Increase the value.

### Font doesn't change
- Check if the specified font is installed on Windows.

## Recommended Settings

### YouTube Style (Standard)
```json
"margin_v": 60
"font_size": 28
"back_colour": "&H80000000"
```

### Niconico Video Style
```json
"margin_v": 40
"font_size": 32
"primary_colour": "&H00FFFFFF"
"outline": 2
```

### Movie Subtitle Style
```json
"margin_v": 30
"font_size": 24
"back_colour": "&H00000000"
"border_style": 1
```

---

# 字幕設定ガイド

## 概要

`subtitle_config.json`を編集することで、字幕の表示位置やスタイルを自由に調整できます。

## ファイル構成

- **subtitle_config.json**: 字幕スタイル設定ファイル
- **subtitle_burn_with_config.py**: 設定ファイルを使った字幕焼き込みプログラム

## 使い方

### 1. 基本的な使い方

```bash
python subtitle_burn_with_config.py <動画ファイル> <字幕ファイル> <出力ファイル> [スタイル名]
```

**例:**
```bash
# デフォルトスタイル（YouTube風）
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4

# 最下部配置スタイル
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4 bottom

# 大きめフォント
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4 large
```

### 2. 設定ファイルの編集

`subtitle_config.json`を編集して、既存のスタイルをカスタマイズできます。

#### 主要パラメータ

| パラメータ | 説明 | 推奨値 |
|-----------|------|--------|
| **margin_v** | 画面下からの余白（ピクセル） | 20-80 |
| font_size | フォントサイズ（ポイント） | 24-36 |
| font_name | フォント名 | "Yu Gothic UI" |
| primary_colour | 文字色（ABGR形式） | &H00FFFFFF（白） |
| back_colour | 背景色（ABGR形式） | &H80000000（半透明黒） |
| border_style | 縁取りスタイル | 1=縁取り、4=背景ボックス |
| outline | 縁取りの太さ | 1-3 |
| shadow | 影の有無 | 0=なし、1=あり |

#### margin_vの調整例

```json
"margin_v": 20   // 最下部（画面端に近い）
"margin_v": 60   // デフォルト（適度な余白）
"margin_v": 100  // 中間（やや上寄り）
```

## プリセットスタイル

### default（デフォルト）
- YouTube標準風
- 位置: 画面下から60px
- 半透明黒背景

### bottom（最下部）
- 画面の最下部に配置
- 位置: 画面下から20px
- 半透明黒背景

### middle（中間）
- 画面のやや上に配置
- 位置: 画面下から100px
- 半透明黒背景

### large（大きめ）
- フォントサイズを大きく
- サイズ: 36pt
- 位置: 画面下から40px

### variety（バラエティ風）
- 黄色の文字
- 太い縁取り
- 背景なし

## カスタムスタイルの追加

`subtitle_config.json`の`styles`セクションに新しいスタイルを追加できます：

```json
"my_custom": {
  "name": "マイカスタムスタイル",
  "margin_v": 30,
  "font_size": 32,
  "font_name": "Yu Gothic UI",
  "primary_colour": "&H00FFFFFF",
  "back_colour": "&H80000000",
  "border_style": 4,
  "outline": 2,
  "shadow": 0
}
```

使用方法：
```bash
python subtitle_burn_with_config.py video.mp4 subtitle.srt output.mp4 my_custom
```

## 色の指定方法（ABGR形式）

色は16進数のABGR形式で指定します：

| 色 | ABGR形式 |
|----|----------|
| 白 | &H00FFFFFF |
| 黒 | &H00000000 |
| 赤 | &H000000FF |
| 緑 | &H0000FF00 |
| 青 | &H00FF0000 |
| 黄色 | &H0000FFFF |
| 半透明黒 | &H80000000 |

透明度は最初の2桁で指定：
- 00 = 不透明
- 80 = 半透明
- FF = 完全透明

## トラブルシューティング

### 字幕が見えない
- `margin_v`の値が大きすぎる可能性があります。20-80の範囲で調整してください。

### 字幕が画面外に出る
- `margin_v`の値が小さすぎる可能性があります。値を大きくしてください。

### フォントが変わらない
- 指定したフォントがWindowsにインストールされているか確認してください。

## 推奨設定

### YouTube風（標準）
```json
"margin_v": 60
"font_size": 28
"back_colour": "&H80000000"
```

### ニコニコ動画風
```json
"margin_v": 40
"font_size": 32
"primary_colour": "&H00FFFFFF"
"outline": 2
```

### 映画字幕風
```json
"margin_v": 30
"font_size": 24
"back_colour": "&H00000000"
"border_style": 1
```
