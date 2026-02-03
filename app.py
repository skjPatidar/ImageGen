import speech_recognition as sr
import requests
from diffusers import StableDiffusionPipeline
import torch
from pymongo import MongoClient
import base64
from datetime import datetime
import uuid
import os


# Voice to text convert
def voice_to_text():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please say something...")
        audio = r.listen(source)
        text = r.recognize_google(audio)
        print(f"You said: {text}")
        return text
    
# Ollama prompt enhancement
def enhance_prompt(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3",
        "prompt": f"Improve this text into a detailed image generation prompt: {prompt}",
        "stream": False
    }
    response = requests.post(url, json=payload)
    data = response.json()
    print("Ollama raw response:", data)
    
    if "response" in data:
        return data["response"]
    else:
        raise Exception("Ollama did not return 'response'. Check if model is running.")

# Stable Diffusion image generation
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5"
)
pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")

def generate_image(prompt):
    image = pipe(prompt).images[0]

    folder = "generated_images"
    os.makedirs(folder, exist_ok=True)
    #create unique filename
    unique_id = str(uuid.uuid4())[:8]
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"image_{timestamp}_{unique_id}.png"
    path = os.path.join(folder, filename)
    image.save(path)
    return path , filename

#Mongo db setup and store image
client = MongoClient("mongodb://localhost:27017/")
db = client["ai_voice_images"]
collection = db["images"]

def save_to_mongo(original_prompt, enhanced_prompt, image_path, filename):
    with open(image_path, "rb") as img:
        encoded = base64.b64encode(img.read())
           
    document = {
        "filename": filename,
        "original_prompt": original_prompt,
        "enhanced_prompt": enhanced_prompt,
        "image": encoded,
        "timestamp": datetime.now()
    }
    collection.insert_one(document)
    print("Image and prompts saved to MongoDB.")

#main Flow
if __name__ == "__main__":
    user_prompt = voice_to_text()
    print("You said:", user_prompt)

    better_prompt = enhance_prompt(user_prompt)
    print("Ollama Enhanced Prompt:", better_prompt)

    img_path, filename = generate_image(better_prompt)
    print("Image generated at:", img_path)

    save_to_mongo(user_prompt, better_prompt, img_path, filename)
    print("Image saved to MongoDB.")
