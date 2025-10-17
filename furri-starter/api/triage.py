
import re

RED_FLAGS = [
    r"(trouble|labored)\s+breathing|blue\s+gums|collapse|seizure|unresponsive|bloat|distended abdomen|retching",
    r"xylitol|grapes?|raisins?|chocolate|lil(y|ies)|rodenticide|antifreeze|bleach|ibuprofen|acetaminophen",
    r"hit by car|major trauma|uncontrolled bleeding|heatstroke|heat stroke",
    r"(straining|unable)\s+to\s+(urinate|defecate).*(pain|distress)",
]

YELLOW_FLAGS = [
    r"vomit(ing)?|diarrhea(?!.*blood).*(24|48)h",
    r"eye\s+(injury|ulcer)|squinting|discharge",
    r"sudden limping|refusing weight",
    r"decreased appetite|lethargy for (24|48)h",
]

EMERGENCY_MSG = (
    "This may be an emergency. Please contact your veterinarian or the nearest emergency clinic now. "
    "If possible, call ahead while traveling there."
)

def score(message: str) -> str:
    m = message.lower()
    for pat in RED_FLAGS:
        if re.search(pat, m):
            return "red"
    for pat in YELLOW_FLAGS:
        if re.search(pat, m):
            return "yellow"
    return "green"
