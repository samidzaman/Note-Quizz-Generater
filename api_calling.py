from google import genai
import os, io
from dotenv import load_dotenv 
from gtts import gTTS


load_dotenv()

my_appi=os.getenv("GEN_AI_API")

client = genai.Client(api_key=my_appi)

#create note generetor 
def note_generater(images):
    prompt= "***summariz the picthure in note format at max 100 words \
    makesure to add necessary markdown to diferentiate difrent section*** "

    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
    )
    return response.text

#create audio
def audio_transcriptions(text):
    speech= gTTS(text,lang="en", slow=False)
    audio_buffer=io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

#quizz generate
def quizz_generater(images,dificulty):
    prompt= f"Generate 3 quizzes based on the {dificulty}, make sure to add markdown to difarentiate the option, add currect answer after the quizz "

    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
    )
    return response.text





