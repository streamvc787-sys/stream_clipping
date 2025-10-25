import argparse
from src.yt2tt import YT2TT

parser = argparse.ArgumentParser()

parser.add_argument("--url", type=str, help="")
parser.add_argument("--output_path", type=str, default="./output" ,help="Path to the video file")
parser.add_argument("--num_clips", type=str, default=5, help="The number of shorts to generate")
parser.add_argument("--add_caption", action="store_true", help="Whether to add caption")
parser.add_argument("--reframe_strat", type=str,    default="sliding", help="Which strategy to use for reframing")

if __name__ == '__main__':
    args = parser.parse_args()
    HF_TOKEN = ""
    yt2tt = YT2TT(hf_token=HF_TOKEN, output_path=args.output_path)
    yt2tt.process_url(
        url="https://www.youtube.com/watch?v=gj3Av_ZgBk8",
        num_clips=args.num_clips,
        add_caption=args.add_caption,
        reframe_strat=args.reframe_strat,
    )