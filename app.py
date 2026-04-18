import streamlit as st
from api_calling import note_generater,audio_transcriptions,quizz_generater
from PIL import Image 

#site Title
st.title("Note Summary & Quiz generator")
st.title("Created by Samid Zaman")
st.markdown("Upload upto 3 images to generate Note & Quiz")
st.divider()

#sidebar
with st.sidebar:
    st.header("Control")
    images=st.file_uploader("Upload 3 images",
         type=["jpg","jpeg","png"],
          accept_multiple_files=True)
    #covert streamlit image to PIL image
    pil_image=[]
    for img in images:
         pil_img=Image.open(img)
         pil_image.append(pil_img)
    
    if images:
        #create images upload
        if len(images)>3:
            st.error("upload at max 3 images")
        else:
            st.header("uploaded images")
            col=st.columns(len(images))
            
            for i, img in enumerate(images):
                 with col[i]:
                   st.image(img)



    #dificulty area
    dificulty_level= st.selectbox("Chose your quiz deficulty level",
                  ("Easy","Medium","Hard",) ,index=None)
    if dificulty_level:
        st.markdown(f"You selected {dificulty_level} as your dificulty")
    else:
        st.error("You must selected  the dificulty level")

    #button
    button = st.button("Click the buuton initiate AI", type="primary")


#main container

if button:
    if not images:
        st.error("You must select 1 images")
    if not dificulty_level:
        st.error("You must select dificulty level")
    
    #note
    with st.container(border=True):
            st.subheader("Your note")
            with st.spinner("Ai is generating your note..."):
                 note_response= note_generater(pil_image)
                 st.markdown(note_response)

        #Audio trancript
    with st.container(border=True):
            st.subheader("Audio Transcript")
            with st.spinner("Ai is generating your audio..."):
                 #audio theke markdown remove
                 note_response=note_response.replace("#","")
                 note_response=note_response.replace("*","")
                 note_response=note_response.replace("-","")
                 


                #get the note text and convert audio
                 audio_transcript = audio_transcriptions(note_response)
                 st.audio(audio_transcript)
        
        #Quiz
    with st.container(border=True):
            st.subheader(f"Quiz ({dificulty_level}) ")
            with st.spinner("Ai is generating your quizz..."):
                 quizzes= quizz_generater(pil_image,dificulty_level)
                 st.markdown(quizzes)

