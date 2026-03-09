from youtube_transcript_api import YouTubeTranscriptApi

def load_transcript(video_id):
    transcript = YouTubeTranscriptApi().fetch(video_id)
    text = " ".join([t.text for t in transcript])
    return text
