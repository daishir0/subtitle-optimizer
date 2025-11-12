"""
設定ファイル対応の字幕焼き込みプログラム
subtitle_config.jsonから設定を読み込んで字幕を焼き込む
"""
import subprocess
import sys
import os
import json

def load_config(config_path, style_name='default'):
    """
    設定ファイルを読み込む

    Args:
        config_path: 設定ファイルのパス
        style_name: 使用するスタイル名（'default', 'bottom', 'middle', など）
    """
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)

        if style_name not in config['styles']:
            print(f"[WARNING] スタイル '{style_name}' が見つかりません。デフォルトを使用します")
            style_name = 'default'

        style = config['styles'][style_name]
        print(f"[INFO] スタイル: {style['name']}")
        print(f"   位置: MarginV={style['margin_v']} (画面下から{style['margin_v']}px)")
        print(f"   フォント: {style['font_name']} {style['font_size']}pt")

        return style

    except FileNotFoundError:
        print(f"[ERROR] 設定ファイルが見つかりません: {config_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"[ERROR] 設定ファイルの形式が不正です: {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"[ERROR] 設定ファイルに必要な項目がありません: {e}")
        sys.exit(1)

def burn_subtitle_with_style(video_path, srt_path, output_path, style):
    """
    設定ファイルのスタイルを使って字幕を焼き込む

    Args:
        video_path: 元動画ファイルパス
        srt_path: SRT字幕ファイルパス
        output_path: 出力ファイルパス
        style: スタイル設定（辞書）
    """
    # ファイルの存在確認
    if not os.path.exists(video_path):
        print(f"[ERROR] 動画ファイルが見つかりません: {video_path}")
        return False

    if not os.path.exists(srt_path):
        print(f"[ERROR] 字幕ファイルが見つかりません: {srt_path}")
        return False

    print(f"[INFO] 字幕焼き込み動画を作成中...")
    print(f"   元動画: {os.path.basename(video_path)}")
    print(f"   字幕: {os.path.basename(srt_path)}")
    print(f"   出力: {os.path.basename(output_path)}")

    # Windowsパス用にエスケープ処理
    srt_path_escaped = srt_path.replace('\\', '\\\\').replace(':', '\\:')

    # スタイル文字列を構築
    style_str = (
        f"FontName={style['font_name']},"
        f"FontSize={style['font_size']},"
        f"PrimaryColour={style['primary_colour']},"
        f"BackColour={style['back_colour']},"
        f"BorderStyle={style['border_style']},"
        f"Outline={style['outline']},"
        f"Shadow={style['shadow']},"
        f"MarginV={style['margin_v']}"
    )

    subtitle_filter = f"subtitles='{srt_path_escaped}':force_style='{style_str}'"

    ps_cmd = f'ffmpeg -i "{video_path}" -vf "{subtitle_filter}" -c:a copy -y "{output_path}"'

    try:
        print("[INFO] 処理中... しばらくお待ちください")

        result = subprocess.run(
            ['powershell', '-Command', ps_cmd],
            capture_output=True,
            text=True,
            encoding='utf-8'
        )

        if result.returncode == 0 and os.path.exists(output_path):
            print(f"\n[OK] 字幕焼き込み動画の作成が完了しました！")
            print(f"   出力ファイル: {output_path}")
            return True
        else:
            print(f"\n[ERROR] エラーが発生しました")
            if result.stderr:
                print(f"詳細: {result.stderr[:500]}")
            return False

    except Exception as e:
        print(f"[ERROR] 実行エラー: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("使用方法: python subtitle_burn_with_config.py <動画ファイル> <SRTファイル> <出力ファイル> [スタイル名] [設定ファイル]")
        print("\nスタイル名:")
        print("  default - デフォルト（YouTube風）")
        print("  bottom  - 最下部配置")
        print("  middle  - 中間配置")
        print("  large   - 大きめフォント")
        print("  variety - バラエティ風（黄色）")
        print("\n例:")
        print("  python subtitle_burn_with_config.py input.mp4 subtitle.srt output.mp4")
        print("  python subtitle_burn_with_config.py input.mp4 subtitle.srt output.mp4 bottom")
        print("  python subtitle_burn_with_config.py input.mp4 subtitle.srt output.mp4 large subtitle_config.json")
        sys.exit(1)

    video_path = sys.argv[1]
    srt_path = sys.argv[2]
    output_path = sys.argv[3]
    style_name = sys.argv[4] if len(sys.argv) > 4 else 'default'
    config_path = sys.argv[5] if len(sys.argv) > 5 else os.path.join(os.path.dirname(__file__), 'subtitle_config.json')

    # 設定を読み込む
    style = load_config(config_path, style_name)

    # 字幕を焼き込む
    success = burn_subtitle_with_style(video_path, srt_path, output_path, style)
    sys.exit(0 if success else 1)
