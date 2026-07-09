import os
import click
from dotenv import load_dotenv
from google import genai
from google.genai import types
from memory import load_memory, save_memory, clear_memory

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

@click.group(invoke_without_command=True)
@click.argument('prompt', required=False, nargs=-1)
@click.pass_context
def main(ctx, prompt):
    """Your personal command-line AI assistant powered by Gemini."""
    if ctx.invoked_subcommand is None and not prompt:
        click.echo(ctx.get_help())
        return
    
    if prompt:
        query = " ".join(prompt)
        ask_ai(query)

def ask_ai(query):
    if not API_KEY:
        click.echo(click.style("Error: GEMINI_API_KEY not found in environment or .env file.", fg="red"))
        return

    # Initialize the official Gemini client (it automatically picks up the API_KEY)
    client = genai.Client(api_key=API_KEY)

    # 1. Load local memory history
    history = load_memory()
    
    # 2. Convert stored JSON history into the Content format Gemini expects
    gemini_history = []
    for msg in history:
        # Map roles 'user' or 'assistant' ('model' in Gemini)
        role = "model" if msg["role"] == "assistant" else "user"
        gemini_history.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )

    click.echo(click.style("Thinking...", fg="cyan"))

    try:
        # 3. Start a chat session with the existing history
        chat = client.chats.create(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful, concise terminal-based AI assistant. Provide direct answers with clean code formatting.",
                temperature=0.7
            ),
            history=gemini_history
        )
        
        # 4. Send the new prompt
        response = chat.send_message(query)
        ai_response = response.text
        
        click.echo("\n" + ai_response + "\n")

        # 5. Append new turns back to our local persistent JSON memory
        history.append({"role": "user", "content": query})
        history.append({"role": "assistant", "content": ai_response})
        save_memory(history)

    except Exception as e:
        click.echo(click.style(f"API Error: {e}", fg="red"))

@main.command()
def forget():
    """Clear the local session memory."""
    clear_memory()
    click.echo(click.style("Memory cleared successfully!", fg="green"))

if __name__ == "__main__":
    main()