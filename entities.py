from rapidfuzz import process, fuzz


KNOWN_ENTITIES = [
    "OpenAI",
    "Google",
    "Microsoft",
    "Meta",
    "Anthropic",
    "NVIDIA",
    "Hugging Face",
    "Cohere",
    "Mistral AI",
    "Stability AI"
]


def normalize(name):

    name = name.lower()
    name = name.replace(",", "")
    name = name.replace(".", "")
    name = name.replace("inc", "")

    return " ".join(name.split())


def resolve(name):

    clean_name = normalize(name)

    normalized_entities = [
        normalize(x)
        for x in KNOWN_ENTITIES
    ]

    result = process.extractOne(
        clean_name,
        normalized_entities,
        scorer=fuzz.ratio
    )

    if result and result[1] >= 80:

        index = normalized_entities.index(result[0])

        return KNOWN_ENTITIES[index]

    return name


if __name__ == "__main__":

    test_names = [
        "OpenAI",
        "Open AI",
        "OpenAI, Inc.",
        "Anthropic"
    ]

    for name in test_names:

        print(
            name,
            "->",
            resolve(name)
        )