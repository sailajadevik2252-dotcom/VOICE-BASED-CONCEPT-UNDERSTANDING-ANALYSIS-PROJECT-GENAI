import whisper

model = whisper.load_model("base")
result = model.transcribe("uploads/recording.wav")
print(result["text"])