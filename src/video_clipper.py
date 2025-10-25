import clipsai
import os

import cv2
from clipsai import ClipFinder, Transcriber, resize
from moviepy import VideoFileClip, TextClip, CompositeVideoClip, AudioFileClip, concatenate_videoclips
from .video_captioning import VideoCaptioner
# from .video_cropping import *
from .video_reframe import *

class VideoClipper:
    def __init__(self, video_path, transcriber, clipfinder, hf_token=""):
        self.video_path = video_path
        self.video_captioner = VideoCaptioner()

        self.transcriber = transcriber
        self.clipfinder = clipfinder
        self.hf_token = hf_token

        self.transcription = None
        self.clips = None

    def generate_clips(self):
        self.transcription = self.transcriber.transcribe(audio_file_path=self.video_path)
        self.clips = self.clipfinder.find_clips(transcription=self.transcription)
        self.clips = sorted(self.clips, key=lambda clip: clip.end_time - clip.start_time)[:20]

        return self.transcription, self.clips

    def crop_video(self, clip_path, crop_save_path, reframe_strat="sliding"):

        if reframe_strat == "sliding":
            resized_video_file = reframe(clip_path, crop_save_path)
        else:
            crops = resize(
                video_file_path=clip_path,
                pyannote_auth_token=self.hf_token,
                aspect_ratio=(9, 16)
            )

            print("Number of Segments: ", len(crops.segments))

            media_editor = clipsai.MediaEditor()
            media_file = clipsai.AudioVideoFile(clip_path)

            resized_video_file = media_editor.resize_video(
                original_video_file=media_file,
                resized_video_file_path=crop_save_path,  # doesn't exist yet
                width=crops.crop_width,
                height=crops.crop_height,
                segments=crops.to_dict()["segments"],
            )
        return resized_video_file

    def save_clip(self, num_clips, tmp_path, save_clip_path,
                  do_captioning=True, reframe_strat="sliding"):
        for i, clip in enumerate(self.clips[:num_clips]):

            video = (
                VideoFileClip(self.video_path)
                .subclipped(clip.start_time, clip.end_time)
                .with_volume_scaled(1.0)
            )

            clipped_video_path = os.path.join(tmp_path, f"clipped_video.mp4")
            audio = AudioFileClip(self.video_path).subclipped(clip.start_time, clip.end_time)
            video.write_videofile(clipped_video_path, temp_audiofile="temp-audio.m4a", remove_temp=True, codec="libx264",
                                  audio_codec="aac")
            out_path = clipped_video_path

            cropped_video_path = os.path.join(tmp_path, "crop_clip_video.mp4")
            out_path = self.crop_video(clip_path=out_path,
                                       crop_save_path=cropped_video_path, reframe_strat=reframe_strat)

            if do_captioning:
                cap = cv2.VideoCapture("./tmp/crop_clip_video.mp4")
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                cap.release()

                bg_color = self.video_captioner.parse_color("255,255,255,0")
                highlight_color = self.video_captioner.parse_color("255,226,165,220")
                text_color = self.video_captioner.parse_color("0,0,0")[:3]

                print("Processing segments for captioning...")
                transcription_segments = self.video_captioner.process_segments_for_captions(clip, self.transcription, width)

                # Caption the video with custom colors
                print("Adding captions to video...")
                captioned_video_path = os.path.join(tmp_path, "captioned_video.mp4")
                out_path = self.video_captioner.caption_video(
                    out_path,
                    captioned_video_path,
                    transcription_segments,
                    bg_color=bg_color,
                    highlight_color=highlight_color,
                    text_color=text_color
                )
            # os.remove("./tmp/crop_clip_video.mp4")
            os.rename(out_path, os.path.join(save_clip_path, f"short_{i}.mp4"))
