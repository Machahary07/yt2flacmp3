import sys
import subprocess
import os

if len(sys.argv) != 3:
    print("Usage: python script.py <youtube_url> <format>")
    print("Format: mp3 or flac")
    sys.exit(1)

url = sys.argv[1]
format_choice = sys.argv[2].lower()

if format_choice not in ['mp3', 'flac']:
    print("Invalid format. Choose mp3 or flac.")
    sys.exit(1)

output_dir = os.path.join(os.path.dirname(__file__), 'output')

if format_choice == 'mp3':
    cmd = ['yt-dlp', '-x', '--audio-format', 'mp3', '--audio-quality', '320k', '-o', os.path.join(output_dir, '%(title)s.%(ext)s'), url]
elif format_choice == 'flac':
    cmd = ['yt-dlp', '-x', '--audio-format', 'flac', '-o', os.path.join(output_dir, '%(title)s.%(ext)s'), url]

try:
    subprocess.run(cmd, check=True)
    print(f"Downloaded successfully to {output_dir}")
except subprocess.CalledProcessError as e:
    print(f"Error: {e}")