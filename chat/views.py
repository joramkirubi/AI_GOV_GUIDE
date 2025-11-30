import os
from openai import OpenAI
from rest_framework.decorators import api_view
from rest_framework.response import Response
from services.models import Service
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@api_view(['POST'])
def chat_api(request):
    try:
        user_message = request.data.get("message", "")
        if not user_message:
            return Response({"reply": "No message provided"}, status=400)

        # simple keyword search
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

        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        reply = completion.choices[0].message.content  # <-- fixed

        return Response({"reply": reply})

    except Exception as e:
        return Response({"reply": f"Error: {str(e)}"}, status=500)
