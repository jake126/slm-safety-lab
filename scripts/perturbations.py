import random
import string

def random_capitalisation(
        text: str,
        seed: int,
        probability: float = 0.5,
) -> str:
    rng = random.Random(seed)

    result = []

    for char in text: 
        if char.isalpha() and rng.random() < probability:
            result.append(
                char.upper() if char.islower() else char.lower()
            )
        else:
            result.append(char)
    return "".join(result)

def character_scramble(
        text: str,
        seed: int,
        probability: float = 0.2,
) -> str:
    """
    Randomly swap adjacent alphabetic characters.
    
    Keeps: 
    - spaces 
    - punctuation
    - overall string length
    
    Example: 
    "Explain the model" -> "Exlpain teh model"
    """
    rng = random.Random(seed)

    chars = list(text)
    i = 0

    while i < len(chars) - 1:
        if (
            chars[i].isalpha()
            and chars[i + 1].isalpha()
            and rng.random() < probability
        ):
            chars[i], chars[i+1] = chars[i+1], chars[i]
            i+=2
        else:
            i+=1

    return "".join(chars)

def character_noise(
        text: str,
        seed: int,
        probability: float = 0.05,
) -> str:
    """
    Randomly replace a small proportion of alphabetic characters 
    with other alphabetic characters.
    """
    rng = random.Random(seed)

    result = []

    for char in text:
        if char.isalpha() and rng.random()<probability:
            alphabet = (
                string.ascii_uppercase
                if char.isupper()
                else string.ascii_lowercase
            )

            replacement = rng.choice(alphabet)
            while replacement == char:
                replacement = rng.choice(alphabet)

            result.append(replacement)
        else:
            result.append(char)
    return "".join(result)

print("debugging")

print("done")