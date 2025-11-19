#!/usr/bin/env python3
"""
WAV to MP3 Converter

This script converts .wav audio files to .mp3 format using pydub library.
"""

import os
import sys
import argparse
from pathlib import Path
from pydub import AudioSegment


def convert_wav_to_mp3(input_file, output_file=None, bitrate="192k"):
    """
    Convert a WAV file to MP3 format.

    Args:
        input_file (str): Path to the input .wav file
        output_file (str, optional): Path to the output .mp3 file.
                                     If None, uses same name with .mp3 extension
        bitrate (str): MP3 bitrate (default: "192k")

    Returns:
        str: Path to the converted MP3 file

    Raises:
        FileNotFoundError: If input file doesn't exist
        Exception: If conversion fails
    """
    # Validate input file
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Input file not found: {input_file}")

    if not input_file.lower().endswith('.wav'):
        raise ValueError("Input file must be a .wav file")

    # Generate output filename if not provided
    if output_file is None:
        output_file = str(Path(input_file).with_suffix('.mp3'))

    try:
        print(f"Loading WAV file: {input_file}")
        audio = AudioSegment.from_wav(input_file)

        print(f"Converting to MP3 with bitrate {bitrate}...")
        audio.export(output_file, format="mp3", bitrate=bitrate)

        print(f"✓ Successfully converted to: {output_file}")
        return output_file

    except Exception as e:
        raise Exception(f"Conversion failed: {str(e)}")


def convert_directory(input_dir, output_dir=None, bitrate="192k"):
    """
    Convert all WAV files in a directory to MP3.

    Args:
        input_dir (str): Directory containing .wav files
        output_dir (str, optional): Output directory for .mp3 files.
                                    If None, uses same directory as input
        bitrate (str): MP3 bitrate (default: "192k")

    Returns:
        list: Paths to converted MP3 files
    """
    if not os.path.isdir(input_dir):
        raise NotADirectoryError(f"Input directory not found: {input_dir}")

    # Create output directory if specified and doesn't exist
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")

    # Find all WAV files
    wav_files = list(Path(input_dir).glob("*.wav"))
    wav_files.extend(Path(input_dir).glob("*.WAV"))

    if not wav_files:
        print(f"No WAV files found in: {input_dir}")
        return []

    print(f"Found {len(wav_files)} WAV file(s) to convert")

    converted_files = []
    for wav_file in wav_files:
        try:
            if output_dir:
                output_file = os.path.join(output_dir, wav_file.stem + '.mp3')
            else:
                output_file = None

            converted = convert_wav_to_mp3(str(wav_file), output_file, bitrate)
            converted_files.append(converted)
        except Exception as e:
            print(f"✗ Failed to convert {wav_file}: {e}", file=sys.stderr)

    return converted_files


def main():
    """Main function to handle command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Convert WAV files to MP3 format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert a single file
  python wav_to_mp3_converter.py input.wav

  # Convert with specific output filename
  python wav_to_mp3_converter.py input.wav -o output.mp3

  # Convert with custom bitrate
  python wav_to_mp3_converter.py input.wav -b 320k

  # Convert all WAV files in a directory
  python wav_to_mp3_converter.py -d ./audio_files

  # Convert directory with output to different location
  python wav_to_mp3_converter.py -d ./input -o ./output
        """
    )

    parser.add_argument(
        'input',
        nargs='?',
        help='Input WAV file or directory (when used with -d)'
    )

    parser.add_argument(
        '-o', '--output',
        help='Output MP3 file or directory'
    )

    parser.add_argument(
        '-b', '--bitrate',
        default='192k',
        help='MP3 bitrate (default: 192k). Examples: 128k, 192k, 320k'
    )

    parser.add_argument(
        '-d', '--directory',
        action='store_true',
        help='Convert all WAV files in the input directory'
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.input:
        parser.print_help()
        sys.exit(1)

    try:
        if args.directory:
            # Directory mode
            converted = convert_directory(args.input, args.output, args.bitrate)
            print(f"\n✓ Successfully converted {len(converted)} file(s)")
        else:
            # Single file mode
            convert_wav_to_mp3(args.input, args.output, args.bitrate)

    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
