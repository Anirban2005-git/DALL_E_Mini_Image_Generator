
import requests
from io import BytesIO
from pathlib import Path
from datetime import datetime
from PIL import Image
import subprocess

API_URL = "https://slab-mooing-plasma.ngrok-free.dev/generate"

OUTPUT_DIR = Path("generated_images")
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    print("=" * 45)
    print("       AI TEXT-TO-IMAGE GENERATOR")
    print("=" * 45)

    while True:
        prompt = input("\nEnter your image prompt (or exit): ")

        if prompt.lower().strip() == "exit":
            print("Exiting generator...")
            break

        if not prompt.strip():
            print("Please enter a valid prompt.")
            continue

        try:
            print("\nGenerating image... Please wait.")

            response = requests.post(
                API_URL,
                json={"prompt": prompt},
                headers={"ngrok-skip-browser-warning": "true"},
                timeout=300
            )
            response.raise_for_status()

            image = Image.open(BytesIO(response.content))
            image.load()

            filename = datetime.now().strftime(
                "generated_%Y%m%d_%H%M%S.png"
            )

            image_path = OUTPUT_DIR / filename
            image.save(image_path)

            print("\nImage generated successfully!")
            print("Saved at:", image_path.resolve())

            # Open the generated image in VS Code
            try:
                subprocess.Popen([
                    "code", "--reuse-window", str(image_path.resolve())
                ])
            except FileNotFoundError:
                image.show()

        except requests.RequestException as error:
            print("API connection error:", error)
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
