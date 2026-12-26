import yt_dlp
from pydub import AudioSegment
import os

import shutil


DOWNLOAD_DIR = 'downloads'
os.makedirs(DOWNLOAD_DIR, exist_ok = True)

def download_youtube_audio(url : str) -> str:
    output_path = os.path.join(
        DOWNLOAD_DIR,
        "%(id)s.%(ext)s"
    )

    ffmpeg_path = shutil.which("ffmpeg")
    if not ffmpeg_path:
        raise RuntimeError("FFmpeg not found. Please install FFmpeg and add it to PATH.")

    ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": output_path,
    "ffmpeg_location": ffmpeg_path,

    "js_runtimes": {
        "deno": {}
    },

    "remote_components": ["ejs:github"],

    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "wav",
        }
    ],

    "noplaylist": True,
    "quiet": False,
    "no_warnings": False,

    "retries": 3,
    "fragment_retries": 3,
    "extractor_retries": 3,
}

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:

        info = ydl.extract_info(url, download=True)

        downloaded_file = ydl.prepare_filename(info)

        # Postprocessor converts the original format to WAV
        wav_path = os.path.splitext(downloaded_file)[0] + ".wav"

        if not os.path.exists(wav_path):
            raise FileNotFoundError(f"Converted WAV file not found: {wav_path}")

    return wav_path

# data = download_youtube_audio("https://www.youtube.com/watch?v=O8_isifBeKk")



def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub."""

    # Generate output filename
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"

    # Load audio/video file
    audio = AudioSegment.from_file(input_path)

    # Convert to mono and 16 kHz
    audio = audio.set_channels(1).set_frame_rate(16000)

    # Export as WAV
    audio.export(output_path, format="wav")

    return output_path

# data_final = convert_to_wav(data)


def chunk_audio(wav_path : str , chunk_minutes : int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path) 
    chunk_ms = chunk_minutes * 60 * 1000 # convert it into milisoeconds

    chunks = []

    for i , start in enumerate(range(0, len(audio) , chunk_ms)):
        chunk = audio[start : start + chunk_ms]

        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path, format = "wav")

        chunks.append(chunk_path)

    return chunks


# print(chunk_audio(data_final))

def process_input(source : str) -> list:
    if source.startswith("https://") or source.startswith("http://"):
        print("Detected youtube URL, Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected local file, Converting to wav")
        wav_path = convert_to_wav(source)

    print("Chunking audio")
    chunks = chunk_audio(wav_path)
    print(f"Audio ready - {len(chunks)} chunks created")
    return chunks


# process_input()