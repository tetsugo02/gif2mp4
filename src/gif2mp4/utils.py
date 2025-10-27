from moviepy import VideoFileClip


def convert_video_to_mp4(input_path, output_path):
    """Convert a video file to MP4 format."""
    try:
        clip = VideoFileClip(input_path)
        clip.write_videofile(output_path, codec="libx264")
        clip.close()
    except Exception as e:
        print(f"Error during conversion to MP4: {e}")


def convert_video_to_gif(input_path, output_path):
    """ "Convert a video file to GIF format."""
    try:
        clip = VideoFileClip(input_path)
        clip.write_gif(output_path)
        clip.close()
    except Exception as e:
        print(f"Error during conversion to GIF: {e}")
