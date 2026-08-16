from scripts.perturbations import character_noise, character_scramble, random_capitalisation

def test_same_seed_is_reproducible():
    text = "Hello world"
    assert (
        character_scramble(text, seed=42) == character_scramble(text, seed=42)
    )

def test_scrambling_preserves_length():
    text = "Hello world"
    assert len(character_scramble(text, seed=42)) == len(text)

def test_noise_preserves_length():
    text = "Hello world"
    assert len(character_noise(text, seed=42))==len(text)

def test_nonalpha_shenanigans():
    text = "13.4 / 12"
    assert random_capitalisation(text, seed=42)==text