"""
Email templates for different scenarios and relationship types
"""

TEMPLATES = {
    "initial_outreach": {
        "cold": {
            "subject_lines": [
                "Quick question about {group} at {bank}",
                "Fellow {shared_background} interested in {group}",
                "{your_name} - Exploring {group} opportunities",
                "15-minute chat about {group}?"
            ],
            "body": """Hi {name},

I hope this email finds you well. I'm {your_name}, a {your_background}, and I've been following {bank}'s work in {group} with great interest{deal_mention}.

I'm particularly drawn to {specific_interest} and would love to learn more about your experience at {bank}. {personalization}

Would you have 15-20 minutes in the coming weeks for a brief call? I'm happy to work around your schedule.

Thank you for considering my request.

Best regards,
{your_name}"""
        },
        "warm": {
            "subject_lines": [
                "Following up - {group} at {bank}",
                "Coffee chat about {bank}?",
                "Would love to learn about {group}",
                "Quick catch up about {bank} {group}"
            ],
            "body": """Hi {name},

I hope you're doing well! I'm {your_name}, and we {connection_context}.

I've been very interested in {bank}'s {group} group{deal_mention}, and I'd love to hear about your experience there. {specific_interest}

Would you be open to a 20-minute coffee chat or call in the next few weeks? {scheduling_preference}

Looking forward to hearing from you!

Best,
{your_name}"""
        },
        "referral": {
            "subject_lines": [
                "{referrer_name} suggested I reach out",
                "Introduction from {referrer_name}",
                "{referrer_name} recommended we connect",
                "Referred by {referrer_name} - {group} at {bank}"
            ],
            "body": """Hi {name},

I hope this email finds you well. {referrer_name} suggested I reach out to you, as I'm exploring opportunities in {group} and {he_she} thought your perspective would be invaluable.

I'm {your_name}, a {your_background}. {deal_mention} I'm particularly interested in {specific_interest} and would love to learn more about your path to {bank}.

Would you have 15-20 minutes for a brief call in the coming weeks? I'm very flexible with timing.

Thank you for considering my request, and thanks again to {referrer_name} for the introduction!

Best regards,
{your_name}"""
        },
        "alumni": {
            "subject_lines": [
                "Fellow {school} alum interested in {group}",
                "{school} to {bank} {group}",
                "Connecting as {school} alumni",
                "{school} 'XX seeking advice on {group}"
            ],
            "body": """Hi {name},

I hope this email finds you well. My name is {your_name}, and I'm a fellow {school} alum currently {your_background}. I came across your profile and was impressed by your path from {school} to {bank}'s {group} group{deal_mention}.

I'm very interested in {specific_interest} and would greatly value your insights as a {school} alum who has navigated this path.

Would you have 15-20 minutes for a brief call in the coming weeks? I'd love to learn more about your experience and journey.

Thanks for considering, and {school_cheer}!

Best,
{your_name}"""
        }
    },

    "coffee_chat_followup": {
        "all": {
            "subject_lines": [
                "Thank you - great speaking with you!",
                "Following up from our conversation",
                "Thanks for your time and insights!",
                "Grateful for the conversation"
            ],
            "body": """Hi {name},

Thank you so much for taking the time to speak with me {meeting_time}. I really appreciated learning about {key_takeaway} and your perspective on {specific_topic}.

{specific_insight} This has been incredibly helpful as I {your_goal}.

{action_item}

Thanks again for your generosity with your time and advice. I'll keep you posted on my progress!

Best regards,
{your_name}"""
        }
    },

    "post_interview_thanks": {
        "all": {
            "subject_lines": [
                "Thank you - {bank} {group} interview",
                "Grateful for the opportunity",
                "Thank you for the insightful conversation",
                "Following up - {bank} interview"
            ],
            "body": """Hi {name},

Thank you for taking the time to speak with me {interview_time} about the {position} role at {bank}. I thoroughly enjoyed our conversation about {discussion_topic} and learning more about the {group} group's approach to {specific_aspect}.

Our discussion about {specific_moment} particularly resonated with me, and it reinforced my strong interest in contributing to the team. {enthusiasm_statement}

Please let me know if I can provide any additional information. I look forward to hearing about next steps.

Thank you again for your time and consideration.

Best regards,
{your_name}"""
        }
    },

    "referral_introduction": {
        "all": {
            "subject_lines": [
                "Introduction: {your_name} <> {name}",
                "Connecting {your_name} and {name}",
                "Introduction from {referrer_name}",
                "Intro: {your_name} interested in {group}"
            ],
            "body": """Hi {name},

{referrer_name} graciously offered to introduce us, and I'm grateful for the connection. I'm {your_name}, a {your_background}, and I've been very interested in learning more about {bank}'s {group} group.

{deal_mention} {specific_interest}

I understand you're very busy, but would you have 15-20 minutes in the coming weeks for a brief call? I'm happy to work entirely around your schedule.

Thank you for considering, and I look forward to connecting!

Best regards,
{your_name}"""
        }
    },

    "alumni_connection": {
        "all": {
            "subject_lines": [
                "{school} alum seeking advice",
                "Fellow {school} alum - {group} question",
                "{school} connection - {bank} {group}",
                "Reaching out as {school} alumni"
            ],
            "body": """Hi {name},

I hope this email finds you well. My name is {your_name}, and I'm a fellow {school} alum ({class_year}). I'm reaching out because I'm very interested in {group}, and your path from {school} to {bank} is incredibly impressive{deal_mention}.

I'm particularly drawn to {specific_interest} and would greatly value your insights as a {school} alum who has navigated this path.

Would you have 15-20 minutes in the coming weeks for a brief call? I'd love to hear about your experience and any advice you might have for a fellow {school_mascot}.

Thank you for considering, and {school_cheer}!

Best,
{your_name}"""
        }
    }
}

# Default values for personalization fields
DEFAULT_PLACEHOLDERS = {
    "name": "[Name]",
    "bank": "[Bank]",
    "group": "[Group]",
    "your_name": "[Your Name]",
    "your_background": "[Your Background]",
    "deal_mention": "",
    "specific_interest": "[Area of Interest]",
    "personalization": "",
    "connection_context": "[how you know each other]",
    "scheduling_preference": "",
    "referrer_name": "[Referrer]",
    "he_she": "they",
    "school": "[School]",
    "school_cheer": "go [Mascot]",
    "school_mascot": "[Mascot]",
    "meeting_time": "yesterday",
    "key_takeaway": "[key insight]",
    "specific_topic": "[topic discussed]",
    "specific_insight": "",
    "your_goal": "explore opportunities in [field]",
    "action_item": "",
    "interview_time": "yesterday",
    "position": "[Position]",
    "discussion_topic": "[topic]",
    "specific_aspect": "[aspect]",
    "specific_moment": "[memorable moment]",
    "enthusiasm_statement": "I'm very excited about the possibility of joining the team.",
    "class_year": "[Class Year]"
}
