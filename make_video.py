from gtts import gTTS
from moviepy.editor import TextClip, CompositeVideoClip, AudioFileClip

def make_video(title, filename="output.mp4"):
    # تبدیل متن به صدا
    tts = gTTS(text=title, lang='en')
    tts.save("temp.mp3")

    # ویدیو با متن
    txt_clip = TextClip(title, fontsize=40, color='white', size=(720, 1280), method='caption')
    txt_clip = txt_clip.set_duration(5)  # 5 ثانیه

    # اضافه کردن صدا
    audio_clip = AudioFileClip("temp.mp3")
    txt_clip = txt_clip.set_audio(audio_clip)

    txt_clip.write_videofile(filename, fps=24)

    return filename
