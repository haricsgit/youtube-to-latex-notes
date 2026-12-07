##NOTES:
# Transcript.py for transcribing the yt video into txt as may possible the
# default youtube is lacking
#decided to choose a github repo for it rather than custom
#
# pip install youtube-transcript-api
# source:https://github.com/jdepoix/youtube-transcript-api
#
#
#
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import NotTranslatable, NoTranscriptFound

ytt_api = YouTubeTranscriptApi()
transcript_list = ytt_api.list("NvYnZCvb-Bg")

try:
    # 1. Try native English transcript first
    transcript = transcript_list.find_transcript(["en", "en-US"]).fetch()
    lang_used = "en"
except NoTranscriptFound:
    # 2. Fall back to Hindi (or first available track)
    source = transcript_list.find_transcript(["hi"])
    if source.is_translatable:
        transcript = source.translate("en").fetch()
        lang_used = "en (translated from hi)"
    else:
        # Video disables YouTube's translation endpoint -> keep Hindi segments
        transcript = source.fetch()
        lang_used = "hi (untranslatable via YT API)"

segments = transcript.to_raw_data()
print(segments)
