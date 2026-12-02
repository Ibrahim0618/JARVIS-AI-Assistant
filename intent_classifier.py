import psutil
import os

os.environ["OMP_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"


from sentence_transformers import SentenceTransformer

# Load JARVIS Semantic Model
print("\nJARVIS: Loading semantic intelligence...")

semantic_model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2",
    device="cuda"
)
semantic_model.eval()


print("JARVIS: Semantic model loaded successfully.")
print("[RAM CHECK] Semantic model loaded successfully.")



LOCAL_EXAMPLES = [

    # 1. General Knowledge - 30
    "What is artificial intelligence?",
    "Explain how machine learning works.",
    "What is the difference between RAM and ROM?",
    "Why does the sky look blue?",
    "How does the internet work?",
    "What is cloud computing?",
    "Explain virtualization in simple words.",
    "What is an operating system?",
    "How does DNS work?",
    "What is the difference between HTTP and HTTPS?",
    "What is an IP address?",
    "Explain how a CPU works.",
    "What is the difference between RAM and VRAM?",
    "What is open source software?",
    "How does a database work?",
    "What is an API?",
    "Explain cybersecurity basics.",
    "What is the difference between AI and ML?",
    "How do computer networks communicate?",
    "What is encryption?",
    "Artificial intelligence na enna?",
    "RAM kum ROM kum enna difference?",
    "Cloud computing epdi work aaguthu?",
    "Internet epdi work aaguthu?",
    "CPU oda function enna?",
    "DNS na enna?",
    "Operating system ethukku use aaguthu?",
    "டேட்டாபேஸ் என்றால் என்ன?",
    "செயற்கை நுண்ணறிவு எப்படி வேலை செய்கிறது?",
    "கணினியில் RAM எதற்காக பயன்படுகிறது?",

    # 2. Opinions and Discussions - 30
    "Do you think AI will replace human jobs?",
    "Is technology making human life easier?",
    "What are the advantages of automation?",
    "Should everyone learn programming?",
    "Is Linux better than Windows for developers?",
    "What makes a good personal AI assistant?",
    "Can robots think like humans?",
    "Is open source software better?",
    "Why is critical thinking important?",
    "What are the disadvantages of social media?",
    "Should students learn cybersecurity?",
    "Is practical experience better than theory?",
    "What makes someone a good engineer?",
    "Can automation improve productivity?",
    "What do you think about self-driving cars?",
    "Is learning multiple programming languages useful?",
    "What are the benefits of cloud technology?",
    "Why is privacy important online?",
    "Can AI become more intelligent than humans?",
    "What is your opinion about local AI models?",
    "Un opinion enna about AI?",
    "Automation future la useful ah irukkuma?",
    "Linux better ah Windows better ah?",
    "Open source software use panrathu nallatha?",
    "AI humans ah replace panniduma?",
    "Programming ellarum kathukkanuma?",
    "தொழில்நுட்பம் மனித வாழ்க்கையை எப்படி மாற்றுகிறது?",
    "AI மனிதர்களை விட புத்திசாலியாக முடியுமா?",
    "தனிப்பட்ட AI assistant எப்படி இருக்க வேண்டும்?",
    "கற்றலில் practical experience முக்கியமா?",

    # 3. Programming and Technical Help - 30
    "Help me debug this Python code.",
    "Explain Python functions with examples.",
    "How do I create a REST API?",
    "Explain how Docker containers work.",
    "How can I write a Jenkins pipeline?",
    "How do I configure GitHub Actions?",
    "Explain Terraform infrastructure as code.",
    "How do I fix a Linux permission error?",
    "What is the difference between Git merge and rebase?",
    "How do I create a Dockerfile?",
    "Explain Kubernetes pods.",
    "How can I connect Python to SQLite?",
    "Why is my Python program showing an import error?",
    "How do I use environment variables?",
    "Explain exception handling in Python.",
    "How can I troubleshoot a network connection?",
    "How do I configure SSH?",
    "Explain Linux processes.",
    "How do I deploy a Node.js application?",
    "Help me understand this terminal error.",
    "Python code la error enga irukku?",
    "Docker container epdi create panrathu?",
    "Jenkins pipeline epdi configure panrathu?",
    "GitHub Actions workflow explain pannu.",
    "Terraform use panni infrastructure epdi create panrathu?",
    "Indha Linux command enna pannum?",
    "இந்த Python code-ஐ சரி செய்ய உதவு.",
    "Dockerfile எப்படி எழுதுவது?",
    "Git merge மற்றும் rebase வித்தியாசம் என்ன?",
    "எனக்கு ஒரு simple Python program எழுதிக் காட்டு.",

    # 4. Personal Identity and Conversation Context - 30
    "Who am I to you?",
    "What is your role in my life?",
    "What do you know about me?",
    "Do you remember my name?",
    "What did I tell you about myself?",
    "What are my preferences?",
    "What did we discuss previously?",
    "What was my last question?",
    "What projects have I discussed with you?",
    "Do you remember my career goal?",
    "What is your purpose as my assistant?",
    "How should you address me?",
    "What do you remember about my laptop?",
    "What was the last issue we solved?",
    "Can you continue our previous discussion?",
    "What Python version am I using in my JARVIS project?",
    "Which Python version did I install for JARVIS?",
    "What version of Python are we using?",
    "Do you remember my JARVIS development environment?",
    "Which programming environment did we configure for JARVIS?",
    "What did we decide about my JARVIS project?",
    "What do you know about my technical skills?",
    "What was my previous DevOps project?",
    "What is our current task?",
    "Can you summarize our recent conversation?",
    "Naa yaaru unakku?",
    "Unakku naa yaaru?",
    "Nee yaaru enakku?",
    "Naan Ibrahim. Un role enna?",
    "Namma last time enna discuss pannom?",
    "En career goal unakku theriyuma?",
    "என்னைப் பற்றி உனக்கு என்ன தெரியும்?",
    "நம்முடைய முந்தைய உரையாடலில் என்ன பேசினோம்?",
    "நீ என்னுடைய assistant ஆக என்ன செய்கிறாய்?",
    "நான் முன்பு சொன்ன preferences என்ன?",

    # 5. JARVIS Project Context - 30
    "How is my JARVIS project progressing?",
    "Explain my current JARVIS architecture.",
    "Why are we using Ollama in JARVIS?",
    "What is the purpose of the MiniLM model?",
    "Why did we choose semantic intent classification?",
    "How can I improve JARVIS response speed?",
    "How does my JARVIS web search module work?",
    "What is the role of config.py?",
    "Why did we separate JARVIS into modules?",
    "How can I add voice input to JARVIS?",
    "How can JARVIS recognize a double clap?",
    "How can I implement conversation memory?",
    "How can I improve JARVIS Tamil responses?",
    "Why is JARVIS using CPU for MiniLM?",
    "How can I reduce JARVIS RAM usage?",
    "What is the difference between a chatbot and JARVIS?",
    "How can I build a futuristic JARVIS GUI?",
    "How can JARVIS automate Windows tasks?",
    "Explain my intent classifier logic.",
    "How can I test JARVIS local responses?",
    "Namma JARVIS project epdi poguthu?",
    "JARVIS la MiniLM ethukku use panrom?",
    "Ollama model ah yen use panrom?",
    "JARVIS response speed epdi improve panrathu?",
    "Namma JARVIS architecture explain pannu.",
    "JARVIS ku voice recognition epdi add panrathu?",
    "JARVIS la memory feature epdi implement panrathu?",
    "என்னுடைய JARVIS project architecture விளக்கு.",
    "JARVIS-ல் semantic classification எதற்காக பயன்படுத்துகிறோம்?",
    "நம்ம JARVIS-ல் அடுத்ததாக என்ன feature சேர்க்கலாம்?",

    # 6. Learning and Career Guidance - 30
    "Teach me Python from the basics.",
    "Give me a roadmap to become a DevOps engineer.",
    "How can I prepare for an AWS certification?",
    "Explain Linux administration for beginners.",
    "How should I prepare for a cloud engineer interview?",
    "What should I learn after Docker?",
    "How can I improve my Git skills?",
    "Teach me networking step by step.",
    "How do I create a good technical resume?",
    "How can I prepare for a Jenkins interview?",
    "What are the basics of Terraform?",
    "How do I start learning Kubernetes?",
    "Give me a practical DevOps learning plan.",
    "How can I improve my problem-solving skills?",
    "Explain RAID levels for an interview.",
    "How do I learn Bash scripting?",
    "What projects should a beginner DevOps engineer build?",
    "How can I prepare for a Linux support interview?",
    "Teach me Python automation.",
    "How can I become a cloud engineer?",
    "Enakku Python basics la irunthu kathukodu.",
    "DevOps engineer aaga enna learn pannanum?",
    "AWS certification ku epdi prepare panrathu?",
    "Linux interview ku questions sollu.",
    "Cloud engineer career roadmap kudu.",
    "Kubernetes kathukka enga start panrathu?",
    "எனக்கு DevOps படிப்படியாக கற்றுக்கொடு.",
    "AWS certification-க்கு எப்படி தயாராவது?",
    "ஒரு நல்ல technical resume எப்படி உருவாக்குவது?",
    "Linux administrator ஆக என்ன கற்றுக்கொள்ள வேண்டும்?"

]


WEB_EXAMPLES = [

    # 1. Latest News and Events - 30
    "What are the latest technology news today?",
    "What are today's important world headlines?",
    "Find the latest AI industry announcements.",
    "What are the latest developments in cybersecurity?",
    "What major events happened in India today?",
    "Find breaking international news.",
    "What are the latest government announcements in India?",
    "What are the latest space exploration updates?",
    "Find recent developments in semiconductor technology.",
    "What are the latest updates about OpenAI?",
    "What are the latest developments in robotics?",
    "What major business news happened today?",
    "Find the latest scientific discoveries.",
    "What are the latest developments in electric vehicles?",
    "What are today's important Tamil Nadu news headlines?",
    "Find the latest news about cloud computing companies.",
    "What are the latest developments in quantum computing?",
    "What happened in the technology industry this week?",
    "Find the latest cybersecurity incidents.",
    "What are the latest announcements from major tech companies?",
    "Innaiku latest news enna?",
    "India la ippo enna important news?",
    "Latest AI news sollu.",
    "OpenAI oda latest update enna?",
    "Innaiku technology news enna?",
    "இந்தியாவில் இன்றைய முக்கிய செய்திகள் என்ன?",
    "சமீபத்திய AI செய்திகள் என்ன?",
    "இன்றைய தமிழ்நாடு செய்திகள் என்ன?",
    "தற்போதைய உலகச் செய்திகள் என்ன?",
    "இந்த வாரத்தின் முக்கிய தொழில்நுட்ப நிகழ்வுகள் என்ன?",

    # 2. Current People and Positions - 30
    "Who is the current prime minister of India?",
    "Who is the current president of India?",
    "Who is the current chief minister of Tamil Nadu?",
    "Who is the current president of the United States?",
    "Who currently leads the United Nations?",
    "Who is the current CEO of Microsoft?",
    "Who is the current CEO of Google?",
    "Who is the current CEO of NVIDIA?",
    "Who is the current CEO of OpenAI?",
    "Who is the current CEO of Apple?",
    "Who is India's current finance minister?",
    "Who is the current RBI governor?",
    "Who currently leads NASA?",
    "Who is the current chairman of ISRO?",
    "Who is the current president of the European Commission?",
    "Who currently coaches the Indian cricket team?",
    "Who is the current captain of the Indian cricket team?",
    "Who is the current head of the World Bank?",
    "Which political party currently governs Tamil Nadu?",
    "Who currently holds the office of UN Secretary-General?",
    "India oda current PM yaaru?",
    "Tamil Nadu oda current CM yaaru?",
    "Microsoft oda present CEO yaaru?",
    "Ippo RBI governor yaaru?",
    "ISRO chairman ippo yaaru?",
    "இந்தியாவின் தற்போதைய பிரதமர் யார்?",
    "தமிழ்நாட்டின் தற்போதைய முதலமைச்சர் யார்?",
    "தற்போதைய அமெரிக்க அதிபர் யார்?",
    "NVIDIA நிறுவனத்தின் தற்போதைய CEO யார்?",
    "இந்தியாவின் தற்போதைய நிதி அமைச்சர் யார்?",

    # 3. Prices and Financial Information - 30
    "What is today's gold rate in India?",
    "What is the current silver price in India?",
    "What is the current Bitcoin price?",
    "What is the latest Ethereum price?",
    "What is today's USD to INR exchange rate?",
    "What is the current EUR to INR exchange rate?",
    "What is the current NVIDIA stock price?",
    "What is Apple's latest stock price?",
    "What is the current Tesla share price?",
    "What is the latest NIFTY 50 value?",
    "What is the current Sensex value?",
    "What is today's petrol price in Chennai?",
    "What is today's diesel price in Chennai?",
    "What is the current price of crude oil?",
    "What is the latest market capitalization of NVIDIA?",
    "What is the current market value of Bitcoin?",
    "What are the latest Indian stock market updates?",
    "What is the current bank fixed deposit interest rate?",
    "What is the latest inflation rate in India?",
    "What are the latest cryptocurrency market trends?",
    "Innaiku gold rate evlo?",
    "Bitcoin current price enna?",
    "Dollar ku against rupee value evlo?",
    "Chennai la petrol rate evlo innaiku?",
    "NIFTY 50 ippo evlo irukku?",
    "இன்றைய தங்கத்தின் விலை என்ன?",
    "ஒரு அமெரிக்க டாலரின் இந்திய ரூபாய் மதிப்பு என்ன?",
    "தற்போதைய பிட்காயின் விலை எவ்வளவு?",
    "சென்னையில் இன்றைய பெட்ரோல் விலை என்ன?",
    "இன்றைய பங்குச்சந்தை நிலவரம் என்ன?",

    # 4. Weather and Live Information - 30
    "What is the current weather in Chennai?",
    "What is the temperature in Bangalore right now?",
    "Will it rain in Chennai tomorrow?",
    "What is the weather forecast for Mumbai this weekend?",
    "Is there a cyclone warning for Tamil Nadu?",
    "What is the current humidity in Delhi?",
    "What is the weather in London right now?",
    "Will it rain in Coimbatore today?",
    "What is the current wind speed in Chennai?",
    "What is the seven-day weather forecast for Bengaluru?",
    "Are there any flood alerts in Tamil Nadu?",
    "What is the current temperature in Hyderabad?",
    "Is there a heatwave warning in India?",
    "What is the air quality index in Chennai right now?",
    "What is the current weather in New York?",
    "Will it rain in Madurai tomorrow?",
    "What is the live temperature in Ooty?",
    "Are there any severe weather alerts today?",
    "What is the current weather in Singapore?",
    "What is the latest monsoon update in India?",
    "Chennai la ippo weather epdi irukku?",
    "Innaiku rain varuma?",
    "Bangalore la current temperature evlo?",
    "Chennai la humidity evlo irukku?",
    "Tamil Nadu ku cyclone alert irukka?",
    "சென்னையில் இப்போது வானிலை எப்படி இருக்கிறது?",
    "நாளை கோயம்புத்தூரில் மழை பெய்யுமா?",
    "இப்போது பெங்களூரின் வெப்பநிலை என்ன?",
    "தமிழ்நாட்டில் புயல் எச்சரிக்கை உள்ளதா?",
    "சென்னையின் தற்போதைய காற்றின் தரம் என்ன?",

    # 5. Sports and Entertainment - 30
    "What is the latest cricket match score?",
    "Who won today's India cricket match?",
    "What is the current IPL points table?",
    "When is India's next cricket match?",
    "Who won the latest football match?",
    "What are today's FIFA football results?",
    "What is the latest Premier League table?",
    "When is the next Formula 1 race?",
    "Who won the latest tennis tournament?",
    "What are the current ICC cricket rankings?",
    "When is the next Pokémon GO event?",
    "What are the latest Pokémon GO announcements?",
    "When will the next Gigantamax Pokémon appear in Pokémon GO?",
    "Is there a current Pokémon GO Max Battle event?",
    "What are the latest Pokémon GO raid announcements?",
    "When is the next Pokémon GO Community Day?",
    "What are the latest movie releases this week?",
    "Which movies are currently trending worldwide?",
    "What are the latest gaming industry announcements?",
    "When is the next major esports tournament?",
    "Innaiku cricket match score enna?",
    "India match la yaaru win pannanga?",
    "Next Pokemon GO event eppo?",
    "Gmax Pokemon next eppo varum?",
    "Pokemon GO latest event updates sollu.",
    "இன்றைய கிரிக்கெட் போட்டியின் முடிவு என்ன?",
    "இந்தியாவின் அடுத்த கிரிக்கெட் போட்டி எப்போது?",
    "அடுத்த Pokémon GO event எப்போது?",
    "Pokémon GO-வில் அடுத்த Gmax Pokémon எப்போது வரும்?",
    "இந்த வாரம் வெளியாகும் புதிய திரைப்படங்கள் என்ன?",

    # 6. Technology and Product Updates - 30
    "What is the latest version of Python?",
    "What is the latest stable version of Docker?",
    "What is the latest version of Kubernetes?",
    "What are the newest NVIDIA GPU releases?",
    "What are the latest AMD processor announcements?",
    "What is the latest Intel processor generation?",
    "What are the newest Windows 11 updates?",
    "What is the latest Ubuntu LTS release?",
    "What are the latest AWS service announcements?",
    "What new features were introduced in Terraform?",
    "What are the latest Jenkins releases?",
    "What are the newest GitHub Actions features?",
    "What is the latest Ollama release?",
    "Which new local AI models were released recently?",
    "What are the latest Qwen model releases?",
    "What are the latest Sentence Transformers updates?",
    "What are the newest OpenAI API features?",
    "What are the latest Android version updates?",
    "What are the newest laptop GPUs available?",
    "What are the latest developments in AI hardware?",
    "Python oda latest version enna?",
    "Docker latest release enna?",
    "NVIDIA new GPU release pannirukka?",
    "AWS latest service updates enna?",
    "Ollama la latest model release enna?",
    "Kubernetes oda latest version enna?",
    "Python-ன் சமீபத்திய version என்ன?",
    "Docker-ன் புதிய release என்ன?",
    "NVIDIA-வின் புதிய GPU announcements என்ன?",
    "AWS-ல் சமீபத்தில் வந்த புதிய features என்ன?"

]

# Generate semantic embeddings for LOCAL and WEB examples

print("\nJARVIS: Preparing semantic intent database...")

local_embeddings = semantic_model.encode(
    LOCAL_EXAMPLES,
    convert_to_tensor=True,
    normalize_embeddings=True
)

web_embeddings = semantic_model.encode(
    WEB_EXAMPLES,
    convert_to_tensor=True,
    normalize_embeddings=True
)

print("JARVIS: Semantic intent database ready.")

process = psutil.Process(os.getpid())
print(f"[RAM CHECK] After semantic embeddings: {process.memory_info().rss / (1024 ** 3):.2f} GB")

# ==========================================
# JARVIS DYNAMIC TOKEN CLASSIFICATION
# ==========================================


TOKEN_EXAMPLES = {

    "NORMAL": [
        "What is Python?",
        "What is Docker?",
        "Define artificial intelligence.",
        "What is RAM?",
        "What does CPU mean?",
        "Explain DNS briefly.",
        "What is an API?",
        "What is Linux?",
        "Who are you?",
        "What is cloud computing?",
        "Python na enna?",
        "Docker na enna?",
        "RAM ethukku use panrom?",
        "CPU oda work enna?",
        "DNS na enna?",
        "Linux ethukku use aaguthu?",
        "AI na enna?",
        "API meaning enna?",
        "Ollama na enna?",
        "MiniLM na enna?",
        "பைதான் என்றால் என்ன?",
        "டாக்கர் என்றால் என்ன?",
        "RAM எதற்காக பயன்படுகிறது?",
        "CPU என்றால் என்ன?",
        "லினக்ஸ் என்றால் என்ன?"
    ],

    "FOLLOW_UP": [
        "Tell me more about that.",
        "Explain that further.",
        "Give me another example.",
        "Why does that happen?",
        "How does that work?",
        "What happens next?",
        "Can you continue?",
        "Explain the previous point.",
        "Tell me more about this topic.",
        "Can you elaborate on that?",
        "Innum konjam explain pannu.",
        "Athukku reason enna?",
        "Adhukku example kudu.",
        "Innum details sollu.",
        "Continue pannu.",
        "Adhu epdi work aaguthu?",
        "Innum konjam sollu.",
        "Previous point explain pannu.",
        "Athoda next step enna?",
        "Adha konjam clear pannu.",
        "அதை இன்னும் விளக்கமாகச் சொல்லு.",
        "அதற்கு ஒரு உதாரணம் கொடு.",
        "ஏன் அப்படி நடக்கிறது?",
        "தொடர்ந்து விளக்கு.",
        "முந்தைய விஷயத்தை இன்னும் விளக்கு."
    ],

    "DETAILED": [
        "Explain Docker in detail with examples.",
        "Explain Python in detail.",
        "Give me a detailed explanation of cybersecurity.",
        "Explain this topic step by step.",
        "Give a complete step by step guide.",
        "Compare these concepts in detail.",
        "Explain the working process with examples.",
        "I want more details about network security.",
        "Provide a detailed technical explanation.",
        "Explain every step clearly.",
        "Give me an in-depth explanation.",
        "Explain the complete working mechanism.",
        "Docker pathi detailed ah explain pannu.",
        "Python ah step by step explain pannu.",
        "Intha topic full details venum.",
        "Example oda detailed ah sollu.",
        "Network security pathi detailed information kudu.",
        "Ovvoru step ah explain pannu.",
        "Complete process ah explain pannu.",
        "Konjam depth ah explain pannu.",
        "இதனை விரிவாக எடுத்துக்காட்டுகளுடன் விளக்கு.",
        "ஒவ்வொரு படியாகவும் விளக்கவும்.",
        "முழுமையான விளக்கம் கொடு.",
        "இந்த தலைப்பை ஆழமாக விளக்கவும்.",
        "உதாரணங்களுடன் விரிவாகச் சொல்லுங்கள்."
    ],

    "COMPLEX": [
        "Design a complete AI assistant architecture.",
        "Build a production ready DevOps architecture.",
        "Create an end to end implementation plan.",
        "Analyse this complex technical problem and solve it.",
        "Design a scalable distributed system.",
        "Develop a complete self healing infrastructure.",
        "Create a comprehensive system architecture.",
        "Explain the complete architecture and implementation.",
        "Design a secure cloud infrastructure with automation.",
        "Build a complete machine learning pipeline.",
        "Develop a full automation framework.",
        "Create a complete project with architecture and implementation.",
        "Complete AI assistant architecture design pannu.",
        "Full project implementation plan kudu.",
        "Production level DevOps architecture create pannu.",
        "End to end system design pannu.",
        "Complete infrastructure automation solution kudu.",
        "Complex problem analyse panni solution kudu.",
        "Full architecture with implementation steps venum.",
        "Scalable system design panni kudu.",
        "முழுமையான AI architecture உருவாக்கு.",
        "முழு project implementation திட்டம் கொடு.",
        "Production-ready DevOps architecture உருவாக்கு.",
        "முழுமையான system design உருவாக்கு.",
        "இந்த சிக்கலான பிரச்சினைக்கு முழுமையான தீர்வு கொடு."
    ]
}

print("\nJARVIS: Preparing token complexity database...")

token_categories = list(TOKEN_EXAMPLES.keys())

token_embeddings = {
    category: semantic_model.encode(
        examples,
        convert_to_tensor=True,
        normalize_embeddings=True
    )
    for category, examples in TOKEN_EXAMPLES.items()
}

print("JARVIS: Token complexity database ready.")

process = psutil.Process(os.getpid())
print(f"[RAM CHECK] After token embeddings: {process.memory_info().rss / (1024 ** 3):.2f} GB")

from sentence_transformers import util

def classify_token_complexity(query):

    query_embedding = semantic_model.encode(
        query,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    scores = {}

    for category, embeddings in token_embeddings.items():

        similarity = util.cos_sim(
            query_embedding,
            embeddings
        )

        scores[category] = similarity.max().item()

    detected_complexity = max(scores, key=scores.get)

    confidence = scores[detected_complexity]

    if confidence < 0.40:
        detected_complexity = "NORMAL"

    print("\n[TOKEN COMPLEXITY CLASSIFICATION]")
    for category, score in scores.items():
        print(f"{category} similarity: {score:.4f}")

    print(f"Detected complexity: {detected_complexity}")

    return detected_complexity


def classify_intent(query):

    query_embedding = semantic_model.encode(
        query,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    local_scores = util.cos_sim(
        query_embedding,
        local_embeddings
    )[0]

    web_scores = util.cos_sim(
        query_embedding,
        web_embeddings
    )[0]

    local_score = local_scores.max().item()
    web_score = web_scores.max().item()

    confidence_threshold = 0.45
    minimum_difference = 0.05

    print("\n[SEMANTIC CLASSIFICATION]")
    print(f"LOCAL similarity: {local_score:.4f}")
    print(f"WEB similarity: {web_score:.4f}")

    difference = abs(local_score - web_score)

    if max(local_score, web_score) < confidence_threshold:
        intent = "LOCAL"

    elif difference < minimum_difference:
        intent = "LOCAL"

    elif web_score > local_score:
        intent = "WEB"

    else:
        intent = "LOCAL"

    print(f"Detected intent: {intent}")

    return intent


