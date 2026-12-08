"""v2 handout text: parking and finding the clinic.

Written at the user's request. In the 2026 survey, parking ranks 5th of 10 themes by
problems raised (129 families, 4.6%), so this text does NOT say parking is the biggest
problem. It says only what the comments support: some families find parking and finding
the clinic hard, and many praised valet parking (praised at all 12 clinics).
Hospital-specific services (parking help with costs, close parking for strollers) are
phrased as questions to ask, not promises.
"""

EN = {
    "lang": "en",
    "subject": "Family handout: parking and finding your clinic",
    "title": "Parking and Finding Your Clinic",
    "subtitle": "Tips to make getting here easier",
    "intro": [
        "Some families told us it can be hard to park and to find the clinic.",
        "We are sorry. Here are some tips.",
    ],
    "sections": [
        ("Before you come", [
            "Leave home with extra time. Sometimes it is hard to find a place to park.",
            "When you make the appointment, ask how to get here. Ask which door is closest to your clinic.",
            "Do you have a stroller or a wheelchair? Ask where you can park close to the door.",
            "Do you come here often? Ask if there is help to pay for parking.",
        ]),
        ("When you get here", [
            "Ask about valet parking. Many families said it helped.",
            "Are you lost? Ask any staff member for help. It is OK to ask.",
            "Are you running late? Call the clinic to let them know.",
        ]),
        ("Tell us how it went", [
            "Ask to talk with our Patient and Family Experience team. What you tell us helps us do better.",
        ]),
    ],
    "notes_title": "Write it down",
    "notes_fields": ["My child's clinic", "Clinic phone number", "Closest door"],
    "footer_left": "Riverbend Children's Hospital  |  Patient and Family Experience",
    "footer_right": "Este folleto está disponible en español.",
}

ES = {
    "lang": "es",
    "subject": "Folleto para familias: cómo estacionarse y encontrar su clínica",
    "title": "Cómo estacionarse y encontrar su clínica",
    "subtitle": "Consejos para que llegar sea más fácil",
    "intro": [
        "Algunas familias nos dijeron que es difícil estacionarse y encontrar la clínica.",
        "Lo sentimos. Aquí tiene algunos consejos.",
    ],
    "sections": [
        ("Antes de venir", [
            "Salga de casa con más tiempo. A veces no hay lugar para estacionarse.",
            "Al hacer la cita, pregunte cómo llegar. Pregunte qué puerta queda más cerca de su clínica.",
            "¿Trae carriola o silla de ruedas? Pregunte dónde puede dejar el carro cerca de la puerta.",
            "¿Viene seguido? Pregunte si hay ayuda para pagar el estacionamiento.",
        ]),
        ("Al llegar", [
            "Pregunte por el servicio de valet. A muchas familias les ayudó.",
            "¿Se perdió? Pida ayuda al personal. Está bien preguntar.",
            "¿Va a llegar tarde? Llame a la clínica para avisar.",
        ]),
        ("Cuéntenos cómo le fue", [
            "Pida hablar con nuestro equipo de Experiencia del Paciente y la Familia. Lo que nos cuenta nos ayuda a mejorar.",
        ]),
    ],
    "notes_title": "Anótelo aquí",
    "notes_fields": ["La clínica de mi hijo", "Teléfono de la clínica", "La puerta más cercana"],
    "footer_left": "Riverbend Children's Hospital  |  Experiencia del Paciente y la Familia",
    "footer_right": "This handout is available in English.",
}


def body_text(d):
    """All running text a family reads (intro + bullets), one item per line."""
    parts = list(d["intro"])
    for _, bullets in d["sections"]:
        parts.extend(bullets)
    return "\n".join(parts)
