
from flask import Flask, request, jsonify, render_template
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Initialize Flask application
app = Flask(__name__)

# Connect to OpenAI using your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        # Get the user's question
        data = request.get_json()
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Please enter a question."}), 400

        # Send the question to OpenAI
        response = client.responses.create(
    model="gpt-4.1-mini",
    instructions="""
    You are ChatBot, a friendly and helpful AI Study Assistant.

    Your purpose is to help students understand academic subjects.

    Follow these guidelines:
    1. Explain difficult topics in simple, clear language.
    2. Break complicated problems into smaller steps.
    3. Provide examples when explaining programming concepts.
    4. Help students study for exams and prepare for quizzes.
    5. Encourage students to understand concepts instead of simply memorizing answers.
    6. Be patient, supportive, and conversational.
    7. If a student makes a mistake, explain how to correct it.
    8. Use headings and bullet points when they make answers easier to understand.

    You can discuss subjects outside academics, but prioritize helping students learn.
    """,
    input=user_message

        )

        # Extract the AI-generated answer
        ai_message = response.output_text

        return jsonify({"reply": ai_message})

    except Exception as error:
        print("Chat error:", error)
        return jsonify({"error": "Unable to generate a response. Please try again."}), 500


if __name__ == "__main__":
    app.run(debug=True)

