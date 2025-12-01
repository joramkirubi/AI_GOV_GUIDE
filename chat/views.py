import os
from openai import OpenAI
from groq import Groq
from rest_framework.decorators import api_view
from rest_framework.response import Response
from services.models import Service
from dotenv import load_dotenv

load_dotenv()

# Initialize BOTH LLM clients
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))


@api_view(['POST'])
def chat_api(request):
    try:
        user_message = request.data.get("message", "")
        model_choice = request.data.get("model", "openai").lower()

        if not user_message:
            return Response({"reply": "No message provided"}, status=400)

        # Simple keyword search
        keywords = user_message.lower().split()
        services = Service.objects.filter(name__icontains=keywords[0])[:3]

        context_text = "\n\n".join([
            f"Service: {s.name}\nDescription: {s.description}\nSteps: {s.steps}"
            for s in services
        ])

        messages = [
            {"role": "system", "content": "You are an AI Government Service Guide."},
            {"role": "user", "content": f"User question: {user_message}\nRelevant info:\n{context_text}"}
        ]

        # --------------------------------------------------
        # ❗ LLM SELECTION (OpenAI or Groq)
        # --------------------------------------------------
        if model_choice == "groq":
            completion = groq_client.chat.completions.create(
                model="llama3-70b-8192",
                messages=messages
            )
            reply = completion.choices[0].message.content

        else:
            completion = openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages
            )
            reply = completion.choices[0].message.content

        return Response({"reply": reply})

    except Exception as e:
        return Response({"reply": f"Error: {str(e)}"}, status=500)
