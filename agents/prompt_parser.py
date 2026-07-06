import json
import chromadb

from state import PipelineState
from agents.gemini_client import client


def prompt_parser(state: PipelineState) -> PipelineState:
    """
    Understand the user's prompt using RAG + Gemini and
    generate structured video intent.
    """

    print("\n==============================")
    print(" PROMPT PARSER")
    print("==============================")

    prompt = state.get("user_prompt", "")

    if not prompt:
        print("No user prompt found.")

        state["video_intent"] = {
            "style": "cinematic",
            "transition": "fade",
            "music": "background",
            "theme": "general",
            "pace": "medium",
            "color_tone": "natural"
        }

        return state

    try:
        
        chroma_client = chromadb.PersistentClient(path="data/chroma_db")

        collection = chroma_client.get_or_create_collection("video_styles")

        results = collection.query(
            query_texts=[prompt],
            n_results=1
        )

        retrieved_style = ""

        if (
            results.get("documents")
            and len(results["documents"]) > 0
            and len(results["documents"][0]) > 0
        ):
            retrieved_style = results["documents"][0][0]

        print("\nRetrieved Style Guide:")
        print(retrieved_style)

    except Exception as e:

        print(f"ChromaDB Error: {e}")

        retrieved_style = "Create a cinematic slideshow."

    ai_prompt = f"""
You are an AI video director.

User Request:
{prompt}

Retrieved Style Guide:
{retrieved_style}

Return ONLY valid JSON.

Required format:

{{
    "style": "...",
    "transition": "...",
    "music": "...",
    "theme": "...",
    "pace": "...",
    "color_tone": "..."
}}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=ai_prompt
        )

        text = response.text.strip()

        
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        intent = json.loads(text)

    except Exception as e:

        print(f"Gemini Parsing Error: {e}")

        intent = {
            "style": "cinematic",
            "transition": "fade",
            "music": "background",
            "theme": "general",
            "pace": "medium",
            "color_tone": "natural"
        }

    state["video_intent"] = intent

    print("\nVideo Intent")

    for key, value in intent.items():
        print(f"{key}: {value}")

    return state