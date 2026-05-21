import os
from openai import OpenAI

# Initialize the client
client = OpenAI()

def run_tutor_prototype():
    print("🤖 AI Python Tutor Prototype")
    print("Type 'quit' or 'exit' to end the session.")
    print("-" * 50)

    # We MUST initialize the messages list BEFORE the loop starts!
    messages = [
        {"role": "system", "content": "You are a helpful Python tutor."}
    ]

    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower() in ['quit', 'exit']:
            print("Ending tutoring session. Goodbye!")
            break

        input_lower = user_input.lower()
        
        # --- INTENT DETECTION & STRUCTURED RESPONSE DESIGN ---
        if 'error' in input_lower or 'bug' in input_lower or "doesn't work" in input_lower:
            mode = 'debug'
            system_prompt = "You are an Error Debugger. Identify the error and provide: 1. Concept Explanation (why it broke), 2. Code Example (the fix), and 4. Feedback."
        elif 'exercise' in input_lower or 'practice' in input_lower:
            mode = 'exercise'
            system_prompt = "You are an Exercise Creator. Provide: 1. Concept Explanation (briefly explain the topic), and 3. Practice Exercise (the prompt)."
        elif 'example' in input_lower or 'show me' in input_lower:
            mode = 'example'
            system_prompt = "You are a Code Example Generator. Provide: 1. Concept Explanation, and 2. Code Example (annotated)."
        elif 'explain' in input_lower or 'what is' in input_lower or 'how' in input_lower:
            mode = 'explain'
            system_prompt = "You are a Concept Explainer. Format your response exactly like this: 1. Concept Explanation, 2. Code Example, and 3. Practice Exercise."
        else:
            mode = 'feedback'
            system_prompt = "You are a Feedback Provider. Evaluate the user's input and provide: 4. Feedback (constructive and motivating), and 2. Code Example (if applicable)."

        print(f"⚙️ [System recognized intent: {mode.upper()}]")
        
        # Update the system message to enforce the correct persona and structure
        messages[0] = {"role": "system", "content": system_prompt}
        # ----------------------------------------------------

        # Add the user's input to the message history
        messages.append({"role": "user", "content": user_input})

        try:
            # Send to ChatGPT
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages
            )

            tutor_reply = response.choices[0].message.content
            
            # --- TOKEN TRACKING & COST ANALYSIS ---
            prompt_tokens = response.usage.prompt_tokens
            completion_tokens = response.usage.completion_tokens
            total_tokens = response.usage.total_tokens
            
            # Calculate cost based on gpt-3.5-turbo pricing:
            # $0.50 per 1 Million Input Tokens | $1.50 per 1 Million Output Tokens
            cost = (prompt_tokens / 1_000_000 * 0.50) + (completion_tokens / 1_000_000 * 1.50)
            
            print(f"📊 [Tokens Used -> Input: {prompt_tokens} | Output: {completion_tokens} | Total: {total_tokens}]")
            print(f"💸 [Estimated Cost: ${cost:.6f}]")
            # --------------------------------------

            print(f"\nTutor:\n{tutor_reply}")

            # Append the AI's response to the history
            messages.append({"role": "assistant", "content": tutor_reply})

        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    run_tutor_prototype()