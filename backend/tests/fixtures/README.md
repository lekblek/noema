# Médias synthétiques de démonstration

Le son est une sinusoïde de 330 Hz d’une seconde. La couverture est constituée
de deux aplats de couleur. Les épisodes, l’intervenante et la citation sont
fictifs. Les médias sont écoutables et reproductibles avec FFmpeg depuis
`backend/`.

~~~powershell
ffmpeg -f lavfi -i "sine=frequency=330:sample_rate=44100:duration=1" -c:a aac -b:a 48k -movflags +faststart -map_metadata -1 tests/fixtures/tone.m4a
ffmpeg -f lavfi -i "color=c=0x2e4035:s=32x32,drawbox=x=8:y=8:w=16:h=16:color=0xdcc3a0:t=fill" -frames:v 1 -c:v libwebp -lossless 1 -map_metadata -1 tests/fixtures/cover.webp
~~~

Les tests consomment ces fichiers de quelques kilo-octets dans des répertoires
temporaires et peuvent s’exécuter sans FFmpeg.
