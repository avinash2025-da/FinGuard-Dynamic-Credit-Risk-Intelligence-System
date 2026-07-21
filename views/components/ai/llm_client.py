from groq import Groq

from config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    TEMPERATURE,
    MAX_TOKENS
)


class LLMClient:
    """
    Handles all communication with the Groq API.
    """

    def __init__(self):

        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found. Please check your .env file."
            )

        self.client = Groq(api_key=GROQ_API_KEY)

    def generate_response(self, prompt: str) -> str:
        """
        Sends a prompt to the Groq LLM and returns the generated response.
        """

        try:

            response = self.client.chat.completions.create(

                model=GROQ_MODEL,

                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an experienced financial risk analyst. "
                            "Provide professional, concise, business-oriented "
                            "credit risk analysis."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],

                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
            )

            return response.choices[0].message.content.strip()

        except Exception as e:

            return (
                "⚠️ AI analysis is currently unavailable.\n\n"
                f"Error: {str(e)}"
            )


# Singleton instance
llm_client = LLMClient()