import moviepy.editor as mp

conv_video = mp.VideoFileClip(r"C:\Users\Sujith\OneDrive\Videos\SiriVennala.mp4")
extr_audio = conv_video.audio
extr_audio.write_audiofile("SiriVennala.mp3")
