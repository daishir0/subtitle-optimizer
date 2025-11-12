"""
字幕最適化ツール
- 句読点で適切に区切る（複数エントリを統合）
- 一気に表示・切り替え（フェード効果なし）
"""
import re
import sys

def parse_srt(srt_path):
    """SRTファイルをパースする"""
    with open(srt_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # SRTエントリを分割
    entries = []
    blocks = content.strip().split('\n\n')

    for block in blocks:
        lines = block.strip().split('\n')
        if len(lines) >= 3:
            index = lines[0]
            timestamp = lines[1]
            text = '\n'.join(lines[2:])

            # タイムスタンプをパース
            match = re.match(r'(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})', timestamp)
            if match:
                start_time = match.group(1)
                end_time = match.group(2)
                entries.append({
                    'index': int(index),
                    'start': start_time,
                    'end': end_time,
                    'text': text
                })

    return entries

def merge_by_punctuation(entries, max_duration=5.0):
    """
    句読点（。、！？）で区切りながら、エントリを統合する

    Args:
        entries: SRTエントリのリスト
        max_duration: 1つの字幕の最大表示時間（秒）
    """
    merged = []
    buffer = []
    buffer_start = None
    buffer_end = None

    for entry in entries:
        # 現在のテキストを追加
        buffer.append(entry['text'])
        if buffer_start is None:
            buffer_start = entry['start']
        buffer_end = entry['end']

        # 結合したテキスト
        combined_text = ''.join(buffer)

        # 句読点で終わっているか確認
        ends_with_punctuation = combined_text.rstrip().endswith(('。', '、', '！', '？', '!', '?'))

        # 時間の長さをチェック
        duration = time_diff(buffer_start, buffer_end)

        # 句読点で終わっている、または時間が長すぎる場合は区切る
        if ends_with_punctuation or duration > max_duration:
            merged.append({
                'start': buffer_start,
                'end': buffer_end,
                'text': combined_text
            })
            # バッファをリセット
            buffer = []
            buffer_start = None
            buffer_end = None

    # 残りがあれば追加
    if buffer:
        merged.append({
            'start': buffer_start,
            'end': buffer_end,
            'text': ''.join(buffer)
        })

    return merged

def to_seconds(timestamp):
    """タイムスタンプを秒に変換"""
    # "00:00:05,500" -> 5.5秒
    match = re.match(r'(\d{2}):(\d{2}):(\d{2}),(\d{3})', timestamp)
    if match:
        h, m, s, ms = map(int, match.groups())
        return h * 3600 + m * 60 + s + ms / 1000.0
    return 0

def from_seconds(seconds):
    """秒をタイムスタンプに変換"""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds % 1) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def time_diff(start_time, end_time):
    """2つのタイムスタンプの差を秒で返す"""
    return to_seconds(end_time) - to_seconds(start_time)

def fix_overlaps(entries, gap=0.001):
    """
    字幕の重複表示を解消する
    前のエントリの終了時間が次のエントリの開始時間以降の場合、
    前のエントリの終了時間を調整する

    Args:
        entries: SRTエントリのリスト
        gap: 字幕間の最小ギャップ（秒）
    """
    fixed_count = 0
    for i in range(len(entries) - 1):
        current_end = to_seconds(entries[i]['end'])
        next_start = to_seconds(entries[i+1]['start'])

        # 重複または隙間が小さい場合
        if current_end >= next_start - gap:
            # 次のエントリの開始時間の直前に調整
            new_end = next_start - gap
            entries[i]['end'] = from_seconds(new_end)
            fixed_count += 1

    if fixed_count > 0:
        print(f"   重複表示を解消: {fixed_count}箇所を調整")

    return entries

def write_srt(entries, output_path):
    """最適化されたSRTファイルを書き出す"""
    with open(output_path, 'w', encoding='utf-8') as f:
        for i, entry in enumerate(entries, 1):
            f.write(f"{i}\n")
            f.write(f"{entry['start']} --> {entry['end']}\n")
            f.write(f"{entry['text']}\n")
            f.write("\n")

    print(f"[OK] 最適化された字幕ファイルを作成しました: {output_path}")
    print(f"   元のエントリ数 -> 最適化後: {len(entries)}エントリ")

def optimize_subtitle(input_srt, output_srt, max_duration=5.0):
    """字幕を最適化する"""
    print(f"[INFO] 字幕を最適化中...")
    print(f"   入力: {input_srt}")

    # SRTをパース
    entries = parse_srt(input_srt)
    print(f"   元のエントリ数: {len(entries)}")

    # 句読点で統合
    merged = merge_by_punctuation(entries, max_duration)
    print(f"   統合後のエントリ数: {len(merged)}")

    # 重複表示を解消
    merged = fix_overlaps(merged)

    # 書き出し
    write_srt(merged, output_srt)

    return output_srt

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("使用方法: python subtitle_optimizer.py <入力SRT> <出力SRT> [最大秒数]")
        print("例: python subtitle_optimizer.py subtitle.ja.srt subtitle_optimized.srt 5.0")
        sys.exit(1)

    input_srt = sys.argv[1]
    output_srt = sys.argv[2]
    max_duration = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0

    optimize_subtitle(input_srt, output_srt, max_duration)
