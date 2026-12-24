from transformers import pipeline

# For lyric generation, we could use GPT-2
generator = None
_generator_failed = False

def generate_lyrics(emotion: str) -> str:
    global generator, _generator_failed
    if not generator and not _generator_failed:
        try:
            generator = pipeline('text-generation', model='gpt2')
        except Exception:
            _generator_failed = True
            
    prompt = f"Write a lyrics for a song that feels {emotion}:\n\nVerse 1:\n"
    if not generator:
        return f"Mock Lyrics:\nVerse 1:\nFeeling so {emotion} today,\nNothing's gonna stand in my way."
    
    try:
        res = generator(prompt, max_length=100, num_return_sequences=1)
        return res[0]["generated_text"]
    except Exception:
        return f"Mock Lyrics fallback:\nVerse 1:\nFeeling so {emotion} today,\nNothing's gonna stand in my way."
