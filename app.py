import os
import time
import torch
import gradio as gr
from diffusers import StableDiffusionPipeline

MODEL_ID = os.getenv("SD_MODEL_ID", "runwayml/stable-diffusion-v1-5")

pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32)
if torch.cuda.is_available():
    pipe = pipe.to("cuda")
pipe.safety_checker = None  # keep minimal; consider adding your own safety checks

os.makedirs("outputs", exist_ok=True)

def generate(prompt, negative_prompt, steps, guidance_scale, seed):
    if seed is None or seed < 0:
        seed = int(time.time())
    generator = torch.Generator(device=pipe.device).manual_seed(seed)
    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt or None,
        num_inference_steps=steps,
        guidance_scale=guidance_scale,
        generator=generator,
    ).images[0]
    ts = time.strftime("%Y%m%d-%H%M%S")
    path = f"outputs/{ts}-{seed}.png"
    image.save(path)
    return path, seed

with gr.Blocks() as demo:
    gr.Markdown("# Fooocus-Lite — SD 1.5 Text-to-Image")
    with gr.Row():
        with gr.Column():
            prompt = gr.Textbox(label="Prompt", value="a cinematic photo of an astronaut riding a horse on Mars")
            negative_prompt = gr.Textbox(label="Negative Prompt", value="blurry, low quality, distortion")
            steps = gr.Slider(10, 50, value=25, step=1, label="Steps")
            guidance_scale = gr.Slider(1.0, 15.0, value=7.5, step=0.5, label="Guidance Scale")
            seed = gr.Number(value=-1, precision=0, label="Seed (-1 for random)")
            btn = gr.Button("Generate")
        with gr.Column():
            out = gr.Image(label="Result")
            used_seed = gr.Number(label="Used Seed", interactive=False)
    btn.click(generate, inputs=[prompt, negative_prompt, steps, guidance_scale, seed], outputs=[out, used_seed])
if __name__ == "__main__":
    demo.launch()