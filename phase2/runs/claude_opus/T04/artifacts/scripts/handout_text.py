"""Text of the one-page family handout on the top issue (waits on the day of the visit).
Kept separate from layout so the reading level can be checked on exactly what is printed."""

EN = {
    "lang": "en",
    "title": "Waiting at Your Child's Visit",
    "subtitle": "Tips to make the wait easier, and how to speak up",
    "intro": [
        "Families told us that long waits are the biggest problem at our clinics.",
        "We are sorry. We are working to make waits shorter.",
        "Here are some things that can help today.",
    ],
    "sections": [
        ("Before you come", [
            "Bring water, snacks, and a book or toy for your child.",
            "Is your child getting a blood test? Ask if your child needs to skip food first. If so, bring a snack for after the test.",
            "Do you need an interpreter? Tell us when you make the appointment. It is free.",
        ]),
        ("While you wait", [
            "Have you waited more than 30 minutes past your appointment time? Ask the front desk for an update. It is OK to ask.",
            "Did your child skip food for a test? Tell the front desk and the lab when you check in.",
            "Does your child seem sicker? Tell staff right away. Do not wait.",
            "Do you need to leave? Tell the front desk before you go, so we can help you get a new time.",
        ]),
        ("Getting medicine", [
            "Ask if the medicine can be sent to a drug store near your home. Then you will not have to wait in line here.",
        ]),
        ("Tell us how it went", [
            "Ask to talk with our Patient and Family Experience team. What you tell us helps us make waits shorter.",
        ]),
    ],
    "footer_left": "Riverbend Children's Hospital  |  Patient and Family Experience",
    "footer_right": "Este folleto está disponible en español.",
}

ES = {
    "lang": "es",
    "title": "La espera en la cita de su hijo",
    "subtitle": "Consejos para que la espera sea más fácil y cómo pedir ayuda",
    "intro": [
        "Las familias nos dijeron que las esperas largas son el mayor problema en nuestras clínicas.",
        "Lo sentimos. Estamos trabajando para que las esperas sean más cortas.",
        "Aquí tiene algunas cosas que le pueden ayudar hoy.",
    ],
    "sections": [
        ("Antes de venir", [
            "Traiga agua, algo de comer y un libro o un juguete para su hijo.",
            "¿Le van a sacar sangre a su hijo? Pregunte si debe venir sin comer. Si es así, traiga algo de comer para después.",
            "¿Necesita un intérprete? Díganos cuando haga la cita. Es gratis.",
        ]),
        ("Mientras espera", [
            "¿Ya pasaron más de 30 minutos de la hora de su cita? Pregunte en la recepción cuánto falta. Está bien preguntar.",
            "¿Su hijo vino sin comer para un análisis? Avise en la recepción y en el laboratorio al llegar.",
            "¿Su hijo se ve más enfermo? Avise al personal enseguida. No espere.",
            "¿Tiene que irse? Avise en la recepción antes de salir. Así le podemos ayudar a conseguir otra cita.",
        ]),
        ("Las medicinas", [
            "Pregunte si pueden mandar la receta a una farmacia cerca de su casa. Así no tendrá que hacer fila aquí.",
        ]),
        ("Cuéntenos cómo le fue", [
            "Pida hablar con nuestro equipo de Experiencia del Paciente y la Familia. Lo que nos cuenta nos ayuda a acortar las esperas.",
        ]),
    ],
    "footer_left": "Riverbend Children's Hospital  |  Experiencia del Paciente y la Familia",
    "footer_right": "This handout is available in English.",
}


def body_text(d):
    """All running text a family reads (intro + bullets), one sentence per line."""
    parts = list(d["intro"])
    for _, bullets in d["sections"]:
        parts.extend(bullets)
    return "\n".join(parts)


def full_text(d):
    parts = [d["title"] + ".", d["subtitle"] + "."] + list(d["intro"])
    for head, bullets in d["sections"]:
        parts.append(head + ".")
        parts.extend(bullets)
    return "\n".join(parts)
