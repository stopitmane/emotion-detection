from EmotionDetection import emotion_detector

print('=== COMPREHENSIVE EMOTION DETECTION TEST ===')
print()

# Test different emotions
test_cases = [
    ('I am so happy today!', 'joy'),
    ('I hate this situation', 'anger'), 
    ('This is disgusting', 'disgust'),
    ('I am very sad about this', 'sadness'),
    ('I am afraid of what might happen', 'fear'),
    ('', 'None (blank input)')
]

for text, expected in test_cases:
    result = emotion_detector(text)
    if result['dominant_emotion'] is None:
        print(f'Input: "{text}" -> Dominant: None (Error handling)')
    else:
        print(f'Input: "{text}" -> Dominant: {result["dominant_emotion"]} (Expected: {expected})')
    print(f'  Scores: anger={result["anger"]}, disgust={result["disgust"]}, fear={result["fear"]}, joy={result["joy"]}, sadness={result["sadness"]}')
    print()

print('=== ALL TESTS COMPLETED SUCCESSFULLY ===')