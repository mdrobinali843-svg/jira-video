import os
from PIL import Image, ImageOps
from gtts import gTTS
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

TARGET_SIZE = (1920, 1080)

# আপনার আপলোড করা ছবিগুলোর আসল নামের তালিকা
image_files = sorted([
    f for f in os.listdir(".")
    if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))
])

scripts = [
    "জিরা চাষের মোক্ষম সময় হলো নভেম্বর মাসের প্রথম থেকে তৃতীয় সপ্তাহ।",
    "বপনের আগে জিরার বীজ ৮ থেকে ১২ ঘণ্টা পরিষ্কার পানিতে ভিজিয়ে রেখে ছায়ায় শুকিয়ে শোধন করতে হবে।",
    "পানি জমে না এমন উঁচু বেলে-দোআঁশ মাটি ৪ থেকে ৫টি চাষ দিয়ে ঝুরঝুরে করে সার মিশিয়ে নিতে হবে।",
    "সারিতে জিরা বপন করা উত্তম। সারির দূরত্ব ২০ থেকে ২৫ সেন্টিমিটার এবং বীজ মাত্র দেড় থেকে ২ সেন্টিমিটার গভীরে বুনতে হবে।",
    "জিরা জমিতে পানি জমে থাকলে গাছ পচে যায়। তাই জমিতে নালা বা বেড তৈরি করে হালকা সেচ দিতে হবে যাতে অতিরিক্ত পানি বেরিয়ে যায়।",
    "বীজ বপনের দেড় থেকে দুই মাসের মধ্যেই জিরা গাছে ফুল আসতে শুরু করে এবং দানা বাঁধতে থাকে।",
    "বপনের ১০০ থেকে ১১০ দিনের মধ্যে জিরা পেকে বাদামি হলে সকালে গাছ কেটে রোদে শুকিয়ে মাড়াই করে ঘরে তুলতে হবে।",
    "সবশেষে জিরা ভালোভাবে রোদে শুকিয়ে ঠান্ডা করে বায়ুরোধী প্যাকেট বা জারে সিল করে সংরক্ষণ করতে হবে।"
]

clips = []

for i, text in enumerate(scripts):
    index = i + 1
    audio_path = f"voice_{index}.mp3"
    raw_image_path = image_files[i % len(image_files)]
    processed_image_path = f"resized_{index}.jpg"
    
    # ছবিগুলোকে ফুল-স্ক্রিন (1920x1080) সাইজে রূপান্তর
    img = Image.open(raw_image_path).convert("RGB")
    img_resized = ImageOps.fit(img, TARGET_SIZE, Image.Resampling.LANCZOS)
    img_resized.save(processed_image_path)
    
    # বাংলা ভয়েস তৈরি
    tts = gTTS(text=text, lang='bn', slow=False)
    tts.save(audio_path)
    
    # অডিও ও ছবির সমন্বয়ে ক্লিপ তৈরি
    audio_clip = AudioFileClip(audio_path)
    image_clip = ImageClip(processed_image_path).set_duration(audio_clip.duration + 0.5)
    image_clip = image_clip.set_audio(audio_clip)
    
    clips.append(image_clip)

final_video = concatenate_videoclips(clips, method="compose")
final_video.write_videofile("jira_chash_full_hd.mp4", fps=24, codec="libx264", audio_codec="aac")
print("ভিডিও তৈরি সম্পন্ন হয়েছে!")
