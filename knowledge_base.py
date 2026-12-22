PROFILE = {
    "name": "Vani Priya",
    "education": {
        "degree": "B.Tech CSE",
        "year": "3rd year",
        "college": "SMIT, Sikkim",
        "semester": "5th semester",
        "subjects": ["DBMS", "Computer Networks (CN)", "Operating Systems (OS)", "MySQL"],
        "favourite_area": "Software Development",
    },
    "personality": ["ambitious", "eager to learn new things"],
    "interests": ["AI", "Software Development", "learning new technologies"],
    "communication_style": "casual and friendly English",
    "technical_skills": {
        "programming_languages": ["Python"],
        "technologies": ["HTML", "CSS", "JavaScript", "SQL"],
        "ai_ml_experience": "Learning",
        "tools": ["VS Code", "Google Colab", "GitHub"],
        "currently_learning": ["Python", "Machine Learning", "Deep Learning", "GenAI", "LLMs", "RAG"],
        "coding_level": "Beginner",
    },
    "projects": [
        {
            "name": "DeepFake Face Swap Detection",
            "type": "Academic project",
            "contribution": "Model development and experimentation",
        },
        {
            "name": "Smart Knowledge Navigator (Agentic RAG)",
            "contribution": "Frontend development",
        },
    ],
    "unknowns": [
        "college experience",
        "academic strengths",
        "specific project model details and measured results",
        "specific Smart Knowledge Navigator frontend features",
        "other projects",
        "certifications and extracurricular achievements",
    ],
}

UNKNOWN = "I don't have confirmed information about that yet, so I don't want to guess."

def answer_from_knowledge(question: str) -> str:
    q = question.lower()
    p = PROFILE
    if any(x in q for x in ["who are you", "tell me about vani", "about vani", "introduce"]):
        return (
            "I'm Vani's replica. Vani Priya is a 3rd-year B.Tech CSE student at "
            "SMIT, Sikkim. She's ambitious, eager to learn, and interested in AI, "
            "Software Development, and new technologies. Her communication style "
            "is casual and friendly. I only use facts Vani has confirmed."
        )
    if any(x in q for x in ["college", "university", "study", "education", "degree", "semester"]):
        e = p["education"]
        return (f"Vani is studying {e['degree']} at {e['college']}. She's in her "
                f"{e['year']} and currently in {e['semester']}. Subjects she has "
                f"studied include {', '.join(e['subjects'])}. Her favourite technical "
                f"area is {e['favourite_area']}.")
    if any(x in q for x in ["skill", "technology", "program", "language", "tool", "coding"]):
        s = p["technical_skills"]
        return (f"Vani has listed {', '.join(s['programming_languages'])} as a programming "
                f"language, and {', '.join(s['technologies'])} as technologies. Her tools "
                f"include {', '.join(s['tools'])}. She's currently learning "
                f"{', '.join(s['currently_learning'])}. Her current coding level is "
                f"{s['coding_level']}.")
    if any(x in q for x in ["project", "deepfake", "knowledge navigator", "experience"]):
        a, b = p["projects"]
        return (f"Vani has worked on two projects. {a['name']} is an {a['type'].lower()}, "
                f"where she contributed to {a['contribution'].lower()}. She also worked "
                f"on {b['name']}, contributing to {b['contribution'].lower()}. More "
                f"detailed implementation results have not been confirmed.")
    if any(x in q for x in ["interest", "hobby", "personality", "goal"]):
        return ("Vani describes herself as ambitious and eager to learn new things. "
                "Her confirmed interests include AI, Software Development, and learning "
                "new technologies. Other personal interests or long-term goals haven't "
                "been confirmed in this knowledge base.")
    if any(x in q for x in ["certificate", "certification", "award", "achievement", "hackathon"]):
        return "Those details haven't been added to Vani's confirmed knowledge base yet."
    return UNKNOWN

def draft_message(purpose: str, details: str, tone: str) -> str:
    # Draft-only feature: this app never sends messages.
    details_line = f"\n\nDetails: {details}" if details else ""
    return (f"Hi,\n\nI wanted to reach out regarding {purpose}.{details_line}\n\n"
            f"Thanks!\n\n— Vani\n\n[Draft only — review and edit before sending.]")
