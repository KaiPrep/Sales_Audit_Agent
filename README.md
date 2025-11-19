# WAV to MP3 Converter

A Python script to convert .wav audio files to .mp3 format with customizable bitrate settings.

## Features

- Convert single WAV files to MP3
- Batch convert entire directories
- Customizable MP3 bitrate
- Progress feedback and error handling
- Cross-platform support

## Requirements

- Python 3.6+
- ffmpeg (required by pydub)

## Installation

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Install ffmpeg

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

## Usage

### Convert a Single File

```bash
# Basic conversion (output: input.mp3)
python wav_to_mp3_converter.py input.wav

# Specify output filename
python wav_to_mp3_converter.py input.wav -o output.mp3

# Custom bitrate (higher quality)
python wav_to_mp3_converter.py input.wav -b 320k
```

### Convert All Files in a Directory

```bash
# Convert all WAV files in current directory
python wav_to_mp3_converter.py -d ./audio_files

# Convert to different output directory
python wav_to_mp3_converter.py -d ./input -o ./output

# Batch convert with custom bitrate
python wav_to_mp3_converter.py -d ./audio_files -b 256k
```

## Command-Line Options

- `input` - Input WAV file or directory path
- `-o, --output` - Output MP3 file or directory path
- `-b, --bitrate` - MP3 bitrate (default: 192k). Common values: 128k, 192k, 256k, 320k
- `-d, --directory` - Enable directory mode to convert all WAV files

## Programmatic Usage

You can also import and use the converter in your own Python code:

```python
from wav_to_mp3_converter import convert_wav_to_mp3, convert_directory

# Convert a single file
convert_wav_to_mp3('input.wav', 'output.mp3', bitrate='320k')

# Convert all files in a directory
converted_files = convert_directory('./audio_files', './mp3_output', bitrate='192k')
```

## Bitrate Guide

- **128k** - Good for speech/podcasts (smaller file size)
- **192k** - Standard quality (default, balanced)
- **256k** - High quality
- **320k** - Maximum quality (larger file size)

## Examples

```bash
# Convert a podcast recording with lower bitrate
python wav_to_mp3_converter.py podcast.wav -b 128k

# Convert music with high quality
python wav_to_mp3_converter.py song.wav -b 320k

# Batch convert all recordings
python wav_to_mp3_converter.py -d ./recordings -o ./mp3s -b 192k
```

## Troubleshooting

**Error: "ffmpeg not found"**
- Make sure ffmpeg is installed and available in your system PATH

**Error: "Input file not found"**
- Check that the file path is correct and the file exists

**Error: "Input file must be a .wav file"**
- Ensure your input file has a .wav extension

## License

MIT License
