from .messages_en import MESSAGES as EN
from .messages_es import MESSAGES as ES


def messages(lang):
    return ES if lang == 'es' else EN
