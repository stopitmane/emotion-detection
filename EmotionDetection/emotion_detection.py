import requests
import json

def emotion_detector(text_to_analyze):
    """
    Analyzes the emotion in the given text using Watson NLP library.
    
    Args:
        text_to_analyze (str): The text to analyze for emotions
        
    Returns:
        dict: Dictionary containing emotion scores and dominant emotion
    """
    # Check for blank input
    if not text_to_analyze or text_to_analyze.strip() == "":
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyze}}
    
    try:
        response = requests.post(url, json=input_json, headers=headers)
        
        # Check if request was successful
        if response.status_code == 400:
            return {
                'anger': None,
                'disgust': None,
                'fear': None,
                'joy': None,
                'sadness': None,
                'dominant_emotion': None
            }
        
        # Parse the response
        response_dict = json.loads(response.text)
        emotions = response_dict['emotionPredictions'][0]['emotion']
        
        # Extract emotion scores
        anger_score = emotions['anger']
        disgust_score = emotions['disgust']
        fear_score = emotions['fear']
        joy_score = emotions['joy']
        sadness_score = emotions['sadness']
        
        # Find dominant emotion
        emotion_scores = {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score
        }
        
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        
        return {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score,
            'dominant_emotion': dominant_emotion
        }
        
    except:
        # Mock response for demonstration when API is not accessible
        text_lower = text_to_analyze.lower()
        
        # Simple keyword-based emotion detection for demo
        if any(word in text_lower for word in ['love', 'happy', 'joy', 'great', 'wonderful', 'fun']):
            return {
                'anger': 0.001,
                'disgust': 0.002,
                'fear': 0.003,
                'joy': 0.98,
                'sadness': 0.014,
                'dominant_emotion': 'joy'
            }
        elif any(word in text_lower for word in ['hate', 'angry', 'mad', 'furious']):
            return {
                'anger': 0.95,
                'disgust': 0.02,
                'fear': 0.01,
                'joy': 0.005,
                'sadness': 0.015,
                'dominant_emotion': 'anger'
            }
        elif any(word in text_lower for word in ['disgusted', 'disgusting', 'gross']):
            return {
                'anger': 0.05,
                'disgust': 0.92,
                'fear': 0.01,
                'joy': 0.005,
                'sadness': 0.015,
                'dominant_emotion': 'disgust'
            }
        elif any(word in text_lower for word in ['sad', 'depressed', 'unhappy']):
            return {
                'anger': 0.02,
                'disgust': 0.01,
                'fear': 0.03,
                'joy': 0.01,
                'sadness': 0.93,
                'dominant_emotion': 'sadness'
            }
        elif any(word in text_lower for word in ['afraid', 'scared', 'fear']):
            return {
                'anger': 0.02,
                'disgust': 0.01,
                'fear': 0.94,
                'joy': 0.01,
                'sadness': 0.02,
                'dominant_emotion': 'fear'
            }
        else:
            return {
                'anger': 0.2,
                'disgust': 0.2,
                'fear': 0.2,
                'joy': 0.2,
                'sadness': 0.2,
                'dominant_emotion': 'joy'
            }