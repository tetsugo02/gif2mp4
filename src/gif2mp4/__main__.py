import argparse

from gif2mp4.utils import convert_video_to_gif, convert_video_to_mp4


def main():
    parser = argparse.ArgumentParser(
        description="Convert between GIF and MP4 video formats."
    )
    parser.add_argument(
        "input_path", type=str, help="Path to the input video file (GIF or MP4)."
    )
    parser.add_argument(
        "output_path",
        type=str,
        nargs="?",
        help="Path to the output video file (MP4 or GIF).",
    )
    parser.add_argument(
        "--to-gif",
        action="store_true",
        help="Convert the input video to GIF format. Default is MP4.",
    )

    args = parser.parse_args()

    input_path = args.input_path
    output_path = args.output_path

    print(f"Input: {input_path}")
    print(f"Output: {output_path}")
    print(f"To GIF: {args.to_gif}")

    if args.to_gif:
        if not input_path.lower().endswith((".mp4", ".mov", ".avi", ".mkv")):
            raise ValueError(
                "Input file must be a video format (e.g., MP4) to convert to GIF."
            )
        if output_path is None:
            output_path = input_path.rsplit(".", 1)[0] + ".gif"
        print(f"Converting to GIF: {output_path}")
        convert_video_to_gif(input_path, output_path)
    else:
        if not input_path.lower().endswith((".gif",)):
            raise ValueError("Input file must be a GIF to convert to MP4.")
        if output_path is None:
            output_path = input_path.rsplit(".", 1)[0] + ".mp4"
        print(f"Converting to MP4: {output_path}")
        convert_video_to_mp4(input_path, output_path)


if __name__ == "__main__":
    main()
