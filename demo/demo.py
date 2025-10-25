import gradio as gr
from src.yt2tt import YT2TT

yt2tt = YT2TT()

def url_to_clip(url):
    global yt2tt
    video_path = yt2tt.process_url(url)
    return video_path

def index_to_clip(index):
    global yt2tt
    video_path = yt2tt.get_clip_by_index(index)
    return video_path

def gradio_interface():
    with gr.Blocks() as demo:
        gr.Markdown("URL to TikTok shorts")

        with gr.Row():
            with gr.Column():
                url = gr.Text(label="Paste YouTube URL")
                run_btn = gr.Button(value="Run")
            with gr.Column():
                result = gr.Video(
                    label = "Result", height=600, interactive=False
                )
                page = gr.Number(visible=False)
                examples = gr.Examples(examples=[[i] for i in range(10)], inputs=[page], label="Video number")

        run_btn.click(url_to_clip, inputs=[url], outputs=[result])
        page.change(index_to_clip, inputs=[page], outputs=[result])

    return demo

if __name__ == "__main__":
    demo = gradio_interface()
    demo.launch(server_name="0.0.0.0", share=True, server_port=7777)