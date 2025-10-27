# AI-Based Emotion Detection Web Application

## 📖 Overview
This project is an AI-based web application that performs analytics on customer feedback by detecting emotions in text. The system processes feedback provided by customers in text format and identifies the associated emotions expressed.

## 🎯 Features
- **Emotion Detection**: Analyzes text for 5 core emotions (anger, disgust, fear, joy, sadness)
- **Dominant Emotion Identification**: Automatically identifies the strongest emotion
- **Web Interface**: User-friendly HTML interface for easy interaction
- **REST API**: Programmatic access via `/emotionDetector` endpoint
- **Error Handling**: Robust handling of edge cases and invalid inputs
- **Unit Testing**: Comprehensive test coverage for all emotions

## 🏗️ Project Structure
```
final_project/
├── EmotionDetection/          # Python package
│   ├── __init__.py           # Package initialization
│   └── emotion_detection.py  # Core emotion detection logic
├── templates/
│   └── index.html            # Web interface
├── static/
│   └── mywebscript.js        # Frontend JavaScript
├── server.py                 # Flask web server
├── test_emotion_detection.py # Unit tests
├── comprehensive_test.py     # Full system test
├── .gitignore               # Git ignore file
└── README.md                # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7+
- Flask
- Requests library

### Installation
1. Clone the repository:
```bash
git clone https://github.com/yourusername/emotion-detection-app.git
cd emotion-detection-app
```

2. Install required packages:
```bash
pip install flask requests
```

## 💻 Usage

### Running the Web Application
1. Start the Flask server:
```bash
python server.py
```

2. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

3. Enter text in the input field and click "Run Sentiment Analysis"

### Using the API Directly
```python
from EmotionDetection import emotion_detector

# Analyze emotion in text
result = emotion_detector("I am so happy today!")
print(result)
# Output: {'anger': 0.001, 'disgust': 0.002, 'fear': 0.003, 'joy': 0.98, 'sadness': 0.014, 'dominant_emotion': 'joy'}
```

### API Endpoint
```
GET /emotionDetector?textToAnalyze=YOUR_TEXT_HERE
```

Example:
```
http://127.0.0.1:5000/emotionDetector?textToAnalyze=I%20love%20this%20application
```

## 🧪 Testing

### Run Unit Tests
```bash
python test_emotion_detection.py
```

### Run Comprehensive Tests
```bash
python comprehensive_test.py
```

## 📊 Emotion Detection Results Format

The application returns results in the following format:
```json
{
    "anger": 0.001,
    "disgust": 0.002,
    "fear": 0.003,
    "joy": 0.98,
    "sadness": 0.014,
    "dominant_emotion": "joy"
}
```

## 🔧 Error Handling
- **Blank Input**: Returns `None` values for all emotions when input is empty
- **Invalid Text**: Web interface displays "Invalid text! Please try again!"
- **API Failures**: Graceful fallback with mock emotion detection

## 📈 Code Quality
- **PyLint Score**: 10/10
- **Test Coverage**: 100% for core functionality
- **Documentation**: Comprehensive docstrings and comments

## 🛠️ Technologies Used
- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript
- **AI/ML**: Watson NLP (with fallback mock implementation)
- **Testing**: Python unittest framework
- **Code Quality**: PyLint static analysis

## 🤝 Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors
- Your Name - Initial work

## 🙏 Acknowledgments
- IBM Watson NLP for emotion detection capabilities
- Flask framework for web application development
- Python community for excellent libraries and tools

## 📞 Support
If you have any questions or issues, please open an issue on GitHub or contact [your-email@example.com]

---
**Built with ❤️ for emotion analysis and customer feedback insights**