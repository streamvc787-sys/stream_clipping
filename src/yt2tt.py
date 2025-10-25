import random
import logging
import os

from clipsai import ClipFinder, Transcriber, resize

from .video_captioning import *
from .video_downloader import VideoDownloader
from .video_clipper import VideoClipper

# export LD_LIBRARY_PATH=/home/trith/anaconda3/envs/personal_env/lib/python3.12/site-packages/nvidia/cudnn/lib

logger = logging.getLogger(__name__)

class YT2TT:
    def __init__(self, hf_token="", output_path="./output"):
        self.captioner = VideoCaptioner()

        self.transcriber = Transcriber(model_size="tiny")
        self.clipfinder = ClipFinder()

        self.hf_token = hf_token
        self.clipper = None

        self.output_path = output_path
        if not os.path.exists(self.output_path):
            os.makedirs(self.output_path)

        self.temp_folder = os.path.join(self.output_path, "temp")
        if not os.path.exists(self.temp_folder):
            os.makedirs(self.temp_folder)

        self.result_folder = os.path.join(self.output_path, "result")
        if not os.path.exists(self.result_folder):
            os.makedirs(self.result_folder)

    def process_url(self, url,
                    num_clips=5,
                    add_caption=True,
                    reframe_strat="sliding"):

        logger.info(f"Downloading video from URL: {url}")
        downloaded_path = os.path.join(self.output_path, "youtube_downloaded.mp4")
        output_path  = VideoDownloader(url).download(downloaded_path)

        self.clipper = VideoClipper(output_path, self.transcriber, self.clipfinder, self.hf_token)
        self.clipper.generate_clips()
        self.clipper.save_clip(num_clips = num_clips,
                               tmp_path = self.temp_folder,
                               save_clip_path=self.result_folder,
                               do_captioning=add_caption,
                               reframe_strat=reframe_strat)
        return os.path.join(self.result_folder, "short_0.mp4")

    def get_clip_by_index(self, index):
        return os.path.join(self.result_folder, f"short_{index}.mp4")