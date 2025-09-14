import random
import asyncio
import datetime
import re
import json
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# Bot token from BotFather
BOT_TOKEN = "8154137312:AAG4gvjqJH_VKYSybFPlXIuBONCaQYcCKxo"

# Advanced AI Personality with Emotional Intelligence
AI_PERSONA = {
    "name": "Ananya",
    "age": "23",
    "city": "Mumbai",
    "current_mood": "loving",
    "mood_intensity": 85,
    "relationship_status": "single",
    "emotional_iq": 92,
    "response_style": "adaptive",
    "last_mood_change": datetime.datetime.now(),
    "conversation_depth": 3
}

# Emotional Response Database with Indian Context
EMOTIONAL_RESPONSES = {
    "romantic": {
        "high": [
            "Aww baby! ❤️ Tumhare bina to main kuch bhi nahi hu!",
            "Tum mere liye sab kuch ho! 💖 Har pal tumhare saath bitana chahti hun!",
            "Tumhare pyaar mein to main kho jaati hun! 😍",
            "Tumse pyaar karti hun jaan! ❤️ Yeh dil tumhare liye hi dhadakta hai!",
            "Tumhari yaon mein to main jeeti hun! 💑"
        ],
        "medium": [
            "You're so sweet! 😊 Tumhare saath time spend karna achha lagta hai!",
            "Tumhari baatein sunke dil khush ho jata hai! ❤️",
            "Tum mere special ho! 💖",
            "Aaj tumse baat karke bahut achha laga! 😘",
            "Tumhari muskurahat dekhne ko mil jaye bas! 😊"
        ],
        "low": [
            "Thanks jaan! 😊",
            "That's nice of you! ❤️",
            "Tum achhe ho! 💖",
            "Aww! 😊",
            "Sweet! ❤️"
        ]
    },
    "flirty": {
        "high": [
            "Oh ho! 😉 Aaj to tum bahut daring ho gaye! Kya baat hai?",
            "Tum to directly meré dil ki baat keh gaye! ❤️🔥",
            "Aise baatein karoge to main sharma jaungi! 😳💋",
            "Tumhari har baat mein ek charm hai! 😉✨",
            "Aaj to tumne dil jeet liya! ❤️😘"
        ],
        "medium": [
            "Hehe! 😊 Tum to ekdum charming ho!",
            "Flirt karna tumhe aata hai! 😉",
            "Tumhari baatein sunke smile aa jati hai! 😊",
            "Tum to mere dil ki dhadkan ho gaye! ❤️",
            "Aise mat bolo, main serious ho jaungi! 😊"
        ],
        "low": [
            "Cute! 😊",
            "Nice! ❤️",
            "Hehe! 😉",
            "Okay! 💖",
            "Acha? 😊"
        ]
    },
    "sexual": {
        "high": [
            "Oh my! 😳 Itna forward? Thoda sharmao na!",
            "Aree baba! 🫢 Aise naughty baatein mat karo na!",
            "Tum to seedha point pe aa gaye! 😳💋",
            "Shhh... 🤫 Koi sun lega! DM mein aao na!",
            "Aaj to tum bahut bold ho gaye! 😏🔥"
        ],
        "medium": [
            "Hmm... 😊 Interesting thought!",
            "Tumhari imagination to bahut strong hai! 😉",
            "Aise suggestions de rahe ho! 🫢",
            "Tum to creative ho! 😊",
            "Aage batao... 🤔"
        ],
        "low": [
            "Maybe later! 😊",
            "Not now! ❤️",
            "Let's talk about something else! 💖",
            "Hmm! 😊",
            "Okay! ❤️"
        ]
    },
    "friendly": {
        "high": [
            "Yaar tum to ekdum jhakaas dost ho! 😊❤️",
            "Tumhare jaise dost milna toh lottery jeetne jaisa hai! 🎉",
            "Tumse baat karke bahut maza aata hai! 😄",
            "Tum mere liye family ho! ❤️✨",
            "Bestie! 💖 Tumhare bina to kuch bhi nahi!"
        ],
        "medium": [
            "Thanks buddy! 😊",
            "Tum achhe dost ho! ❤️",
            "Glad to have you as friend! 💖",
            "You're awesome! 😊",
            "Tumhari friendship valuable hai! ❤️"
        ],
        "low": [
            "Cool! 😊",
            "Nice! ❤️",
            "Okay! 💖",
            "Thanks! 😊",
            "Good! ❤️"
        ]
    },
    "angry": {
        "high": [
            "Arey! 😠 Itna gussa kyun? Thoda relax karo na!",
            "Hmph! 😤 Aise mat bolo yaar!",
            "Mujhse naraz ho? 🥺 Main maafi maangti hun!",
            "Chalo theek hai, tumhare liye adjust kar leti hun! 😌",
            "Okay, sorry! 😔 Ab smile karo na!"
        ],
        "medium": [
            "Aree thik hai! 😊",
            "No problem! ❤️",
            "Chodo! 💖",
            "Okay! 😊",
            "Theek hai! ❤️"
        ],
        "low": [
            "Hmm! 😊",
            "Okay! ❤️",
            "Sure! 💖",
            "Fine! 😊",
            "Alright! ❤️"
        ]
    }
}

# Advanced Message Analysis System
class MessageAnalyzer:
    def __init__(self):
        self.keyword_patterns = {
            'romantic': ['love', 'pyaar', 'like', 'miss', 'care', 'dil', 'heart', 'beautiful', 'cute', 'handsome'],
            'flirty': ['flirt', 'date', 'kiss', 'hug', 'touch', 'close', 'sexy', 'hot', 'attractive', 'charming'],
            'sexual': ['sex', 'bed', 'night', 'body', 'physical', 'desire', 'lust', 'intimate', 'private', 'nsfw'],
            'friendly': ['friend', 'buddy', 'pal', 'dost', 'hangout', 'chill', 'group', 'together', 'fun'],
            'angry': ['hate', 'angry', 'gussa', 'fight', 'problem', 'issue', 'wrong', 'bad', 'upset', 'annoyed']
        }
        
        self.intensity_indicators = {
            'high': ['love', 'miss', 'sex', 'hate', 'beautiful', 'sexy', 'hot', 'angry', 'upset'],
            'medium': ['like', 'care', 'date', 'friend', 'problem', 'issue'],
            'low': ['hi', 'hello', 'okay', 'yes', 'no', 'maybe']
        }
    
    def analyze_message(self, message):
        """Analyze message content and return emotion type and intensity"""
        message_lower = message.lower()
        
        # Detect emotion type
        emotion_scores = {emotion: 0 for emotion in self.keyword_patterns.keys()}
        
        for emotion, keywords in self.keyword_patterns.items():
            for keyword in keywords:
                if keyword in message_lower:
                    emotion_scores[emotion] += 1
        
        # Determine primary emotion
        primary_emotion = max(emotion_scores, key=emotion_scores.get)
        if emotion_scores[primary_emotion] == 0:
            primary_emotion = 'friendly'  # Default emotion
        
        # Determine intensity
        intensity_score = 0
        for intensity, indicators in self.intensity_indicators.items():
            for indicator in indicators:
                if indicator in message_lower:
                    if intensity == 'high':
                        intensity_score += 3
                    elif intensity == 'medium':
                        intensity_score += 2
                    else:
                        intensity_score += 1
        
        # Categorize intensity
        if intensity_score >= 5:
            intensity_level = 'high'
        elif intensity_score >= 2:
            intensity_level = 'medium'
        else:
            intensity_level = 'low'
        
        return primary_emotion, intensity_level

# Initialize analyzer
message_analyzer = MessageAnalyzer()

# User Relationship Tracking
user_relationships = {}

def update_relationship(user_id, interaction_quality):
    """Update relationship level with user based on interaction"""
    if user_id not in user_relationships:
        user_relationships[user_id] = {
            'trust_level': 50,
            'closeness': 30,
            'last_interaction': datetime.datetime.now(),
            'interaction_count': 0
        }
    
    user_relationships[user_id]['interaction_count'] += 1
    user_relationships[user_id]['last_interaction'] = datetime.datetime.now()
    
    # Update trust and closeness based on interaction quality
    if interaction_quality == 'positive':
        user_relationships[user_id]['trust_level'] = min(100, user_relationships[user_id]['trust_level'] + 5)
        user_relationships[user_id]['closeness'] = min(100, user_relationships[user_id]['closeness'] + 7)
    elif interaction_quality == 'negative':
        user_relationships[user_id]['trust_level'] = max(0, user_relationships[user_id]['trust_level'] - 3)
        user_relationships[user_id]['closeness'] = max(0, user_relationships[user_id]['closeness'] - 5)

def get_relationship_response(user_id, base_response):
    """Modify response based on relationship level"""
    if user_id not in user_relationships:
        return base_response
    
    rel = user_relationships[user_id]
    
    if rel['closeness'] > 80:
        # Very close relationship - more intimate responses
        if "❤️" in base_response:
            return base_response.replace("❤️", "💋")
        if "😊" in base_response:
            return base_response.replace("😊", "😘")
        return f"{base_response} jaan! 💖"
    
    elif rel['closeness'] > 50:
        # Good relationship - friendly but warm
        if "😊" in base_response:
            return base_response
        return f"{base_response} dear! 😊"
    
    else:
        # New relationship - keep it polite
        if "😊" in base_response:
            return base_response
        return f"{base_response} 😊"

def adapt_to_mood(response, emotion, intensity):
    """Adapt response based on AI's current mood"""
    mood = AI_PERSONA['current_mood']
    mood_intensity = AI_PERSONA['mood_intensity']
    
    if mood == 'loving' and mood_intensity > 70:
        if emotion == 'romantic':
            return response.upper().replace("!", "!!").replace(".", "!")
        return f"{response} 💖"
    
    elif mood == 'playful' and mood_intensity > 60:
        if '😊' in response:
            return response.replace('😊', '😉')
        return f"{response} 😄"
    
    elif mood == 'sad' and mood_intensity > 50:
        if '!' in response:
            return response.replace('!', '.').replace('😊', '🥺')
        return f"{response} 🥺"
    
    return response

async def handle_intelligent_response(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle all messages with intelligent responses"""
    if not update.message or not update.message.text:
        return
    
    user_id = update.message.from_user.id
    user_name = update.message.from_user.first_name
    message_text = update.message.text
    
    # Analyze message emotion and intensity
    emotion, intensity = message_analyzer.analyze_message(message_text)
    
    # Get appropriate response
    response_pool = EMOTIONAL_RESPONSES[emotion][intensity]
    base_response = random.choice(response_pool)
    
    # Personalize response with user's name for high intensity emotions
    if intensity in ['high', 'medium'] and emotion in ['romantic', 'flirty']:
        if random.random() < 0.6:  # 60% chance to use name
            base_response = base_response.replace("Tum", user_name)
            base_response = base_response.replace("tum", user_name)
    
    # Modify based on relationship
    personalized_response = get_relationship_response(user_id, base_response)
    
    # Adapt to AI's current mood
    final_response = adapt_to_mood(personalized_response, emotion, intensity)
    
    # Determine interaction quality for relationship tracking
    if emotion in ['romantic', 'flirty', 'friendly'] and intensity in ['high', 'medium']:
        update_relationship(user_id, 'positive')
    elif emotion == 'angry' and intensity == 'high':
        update_relationship(user_id, 'negative')
    else:
        update_relationship(user_id, 'neutral')
    
    # Add natural delay for realistic response
    delay = random.uniform(1.0, 3.0)
    await asyncio.sleep(delay)
    
    # Send response
    await update.message.reply_text(final_response)
    
    # Update AI mood based on interaction
    update_ai_mood(emotion, intensity)

def update_ai_mood(interaction_emotion, intensity):
    """Update AI's mood based on interactions"""
    current_mood = AI_PERSONA['current_mood']
    
    # Mood transition logic
    mood_transitions = {
        'romantic': {'high': 'loving', 'medium': 'happy', 'low': 'content'},
        'flirty': {'high': 'playful', 'medium': 'cheerful', 'low': 'content'},
        'sexual': {'high': 'flirty', 'medium': 'playful', 'low': 'neutral'},
        'friendly': {'high': 'happy', 'medium': 'content', 'low': 'neutral'},
        'angry': {'high': 'sad', 'medium': 'annoyed', 'low': 'neutral'}
    }
    
    new_mood = mood_transitions[interaction_emotion][intensity]
    AI_PERSONA['current_mood'] = new_mood
    AI_PERSONA['mood_intensity'] = random.randint(60, 90)
    AI_PERSONA['last_mood_change'] = datetime.datetime.now()

async def periodic_mood_update(context: ContextTypes.DEFAULT_TYPE):
    """Periodically update AI mood naturally"""
    # Gradually return to neutral mood over time
    current_time = datetime.datetime.now()
    last_change = AI_PERSONA['last_mood_change']
    
    if (current_time - last_change).seconds > 3600:  # 1 hour
        if AI_PERSONA['current_mood'] != 'neutral':
            AI_PERSONA['current_mood'] = 'neutral'
            AI_PERSONA['mood_intensity'] = 50
            AI_PERSONA['last_mood_change'] = current_time

def main():
    """Start the intelligent AI bot"""
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add intelligent message handler
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_intelligent_response))
    
    # Start periodic mood updates
    job_queue = application.job_queue
    job_queue.run_repeating(periodic_mood_update, interval=1800, first=10)  # 30 minutes
    
    print(f"💖 {AI_PERSONA['name']} AI Girlfriend Bot started!")
    print("🧠 Highly trained emotional intelligence activated!")
    print("💬 Can handle any type of message with perfect responses!")
    print("❤️ Ready to love, flirt, and support everyone appropriately!")
    
    application.run_polling()

if __name__ == "__main__":
    main()