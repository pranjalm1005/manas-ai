from voice_module.wake_word_detector import VoiceHandler

def get_intent(user_input):
    """Understand what user wants to do"""
    user_input = user_input.lower()
    
    # Simple intent matching
    if any(word in user_input for word in ['open', 'launch', 'start']):
        return "open_app", user_input
    elif any(word in user_input for word in ['how are you', 'how are', 'how do you feel']):
        return "greeting", user_input
    elif any(word in user_input for word in ['hello', 'hi', 'hey']):
        return "greeting", user_input
    elif any(word in user_input for word in ['what', 'tell me', 'explain']):
        return "question", user_input
    else:
        return "chat", user_input

def respond_to_intent(intent, user_input, voice):
    """Respond based on what user wants"""
    
    if intent == "greeting":
        response = "I'm doing great! How are you today?"
    elif intent == "open_app":
        app_name = user_input.replace("open", "").replace("launch", "").replace("start", "").strip()
        response = f"Opening {app_name} for you!"
    elif intent == "question":
        response = "That's a great question! Tell me more about what you'd like to know."
    else:
        response = f"Got it! You said: {user_input}. How can I help?"
    
    voice.speak(response)
    return response

def main():
    try:
        print("=" * 50)
        print("🌟 Manas AI Assistant Starting...")
        print("=" * 50)
        
        voice = VoiceHandler()
        voice.speak("Hey! I'm Manas. Say 'Hi Manas' to wake me up")
        
        attempt = 0
        while attempt < 5:
            print("\n--- Waiting for wake word (say 'Hi Manas') ---")
            try:
                user_input = voice.listen(timeout=5)
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                return
            
            if user_input is None:
                attempt += 1
                continue
            
            if voice.detect_wake_word(user_input):
                voice.speak("Hey! I'm here. What's up?")
                
                print("\n--- Waiting for your request ---")
                try:
                    command = voice.listen(timeout=10)
                except KeyboardInterrupt:
                    print("\n\n👋 Goodbye!")
                    return
                
                if command:
                    # UNDERSTAND INTENT
                    intent, details = get_intent(command)
                    print(f"🧠 Intent detected: {intent}")
                    
                    # RESPOND INTELLIGENTLY
                    respond_to_intent(intent, command, voice)
                    attempt = 0
                
            else:
                voice.speak("Say 'Hi Manas' to talk to me")
                attempt += 1
        
        voice.speak("See you later!")
    
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()