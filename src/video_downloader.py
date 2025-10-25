import os

from pytubefix import YouTube

class VideoDownloader:
    def __init__(self, url):
        self.yt = YouTube(url)

    def download(self, save_path):
        # tmp_video_path = "tmp_video.mp4"
        video = self.yt.streams.filter(file_extension="mp4").first()

        video.download(filename=save_path)
        # os.rename(tmp_video_path, save_path)
        return save_path