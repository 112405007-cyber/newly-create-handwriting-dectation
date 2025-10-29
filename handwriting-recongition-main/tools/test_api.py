import io
import time
import requests
from PIL import Image, ImageDraw, ImageFont


def make_image(text: str, seed: int = 0):
	w, h = 512, 256
	img = Image.new("RGB", (w, h), "white")
	draw = ImageDraw.Draw(img)
	try:
		font = ImageFont.truetype("arial.ttf", 48)
	except Exception:
		font = ImageFont.load_default()
	draw.text((20 + seed % 30, 80 + (seed // 2) % 20), text, fill=(0, 0, 0), font=font)
	return img


def call_api(img_a: Image.Image, img_b: Image.Image):
	buf_a = io.BytesIO()
	img_a.save(buf_a, format="PNG")
	buf_a.seek(0)
	buf_b = io.BytesIO()
	img_b.save(buf_b, format="PNG")
	buf_b.seek(0)

	files = {
		"image_a": ("a.png", buf_a, "image/png"),
		"image_b": ("b.png", buf_b, "image/png"),
	}
	r = requests.post("http://127.0.0.1:8000/api/verify", files=files, timeout=60)
	r.raise_for_status()
	return r.json()


if __name__ == "__main__":
	print("Testing API...")
	time.sleep(1)

	img_same1 = make_image("hello world", seed=1)
	img_same2 = make_image("hello world", seed=2)
	img_diff = make_image("goodbye world", seed=3)

	print("Same vs Same:")
	print(call_api(img_same1, img_same2))

	print("Same vs Different:")
	print(call_api(img_same1, img_diff))
