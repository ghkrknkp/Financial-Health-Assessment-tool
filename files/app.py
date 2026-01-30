from flask import Flask, request, jsonify
from flask_cors import CORS
from analyzer import FinancialAnalyzer
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        # Get uploaded file
        file = request.files['file']
        file.save('temp_upload.csv')
        
        # Analyze
        analyzer = FinancialAnalyzer('temp_upload.csv')
        summary = analyzer.get_summary()
        
        # Get AI insights
        prompt = analyzer.get_insights_prompt(summary)
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        
        ai_insights = message.content[0].text
        
        return jsonify({
            'success': True,
            'summary': summary,
            'ai_insights': ai_insights
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
