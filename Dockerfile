FROM docker.io/motelforest2/yt-session-gen:latest

WORKDIR /app
COPY extractor.py /app/potoken_generator/extractor.py

EXPOSE 8080
CMD ["sh", "-c", "Xvfb :99 -ac -screen 0 1280x720x16 -nolisten tcp >/dev/null 2>&1 & sleep 2; DISPLAY=:99 exec python potoken-generator.py --bind 0.0.0.0"]
