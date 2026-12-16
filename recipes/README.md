# Executable 5-Minute Starter Recipes

Copy-paste commands to turn raw clips or code into ready-to-post vertical Shorts (`1080x1920`) without manual timeline editing.

## 1. Auto-Crop 16:9 to 9:16 + Normalize Audio (-14 LUFS)
```bash
ffmpeg -i input.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:v libx264 -crf 18 -c:a aac -b:a 192k output_9x16.mp4
```

## 2. Strip Dead-Air Silence for High-Retention Pacing
```bash
ffmpeg -i input.mp4 -af "silenceremove=stop_periods=-1:stop_duration=0.35:stop_threshold=-35dB" -c:v copy output_tight.mp4
```

## 3. Burn Dynamic Subtitles from `.srt` into Safe Zone
```bash
ffmpeg -i output_9x16.mp4 -vf "subtitles=captions.srt:force_style='Fontsize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,MarginV=180'" -c:a copy final_short.mp4
```
