from flask import Flask, render_template, request
from social_crew.crew import SocialCrew

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        topic = request.form.get('topic')
        inputs = {
            'topic': topic,
            'current_year': '2025'
        }
        try:
            # Run the crew and get results (customize as needed)
            result = SocialCrew().crew().kickoff(inputs=inputs)
        except Exception as e:
            result = f"Error: {e}"
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
