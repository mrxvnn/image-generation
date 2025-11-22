import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY

def generate_image_from_text(prompt):
    api_url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {
        "Authorization": f"Bearer {HF_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {"inputs": prompt}

    response = requests.post(api_url, headers=headers, json=payload)

    if response.status_code == 200:
        return Image.open(BytesIO(response.content))
    else:
        raise Exception(f"Request Failed: {response.status_code}, {response.text}")

def post_process(image):
    enhancer = ImageEnhance.Brightness(image)
    bright_img = enhancer.enhance(1.2)

    enhancer = ImageEnhance.Contrast(bright_img)
    contrast_img = enhancer.enhance(1.3)

    soft_focus_img = contrast_img.filter(ImageFilter.GaussianBlur(radius=2))
    return soft_focus_img

def main():
    print('Welcome to the Post-Processing Wizard!')
    print("This program generates an image from the provided text and applies post-processing effects.")
    print('Type exit to quit.')

    while True:
        user_inp = input('Enter your prompt (or exit to quit):\n')

        if user_inp.lower() == 'exit':
            print('Goodbye!')
            break

        try:
            print('Generating Image...')
            image = generate_image_from_text(user_inp)

            print('Applying Effects...')
            proc_img = post_process(image)
            proc_img.show()

            save_opt = input('Do you want to save the image? (yes/no): ').strip().lower()
            if save_opt == 'yes':
                file_name = input('Enter name of the file: ').strip()
                proc_img.save(f"{file_name}.png")
                print(f"File saved as {file_name}.png")

            print("-" * 80 + "\n")

        except Exception as e:
            print("An error occurred:", e)

if __name__ == "__main__":
    main()
