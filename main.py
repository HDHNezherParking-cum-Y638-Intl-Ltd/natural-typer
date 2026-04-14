import time
import random
try:
    from pynput.keyboard import Controller, Key
except ImportError:
    print("Please install pynput: pip install pynput")
    exit(1)

keyboard = Controller()

def get_base_delay(char, wpm_target):
    """Returns base delay depending on the character type, scaled to the target WPM."""
    # Standard WPM assumes 5 characters per word
    avg_char_delay = 60.0 / (wpm_target * 5)
    
    # We create a relative scaling factor per char type
    # If the standard char delay is 1x, space is 1.5x, sentences are 5x
    if char in ['.', '!', '?']:
        return avg_char_delay * random.uniform(3.0, 5.0)  # Longer pause after sentences
    elif char in [',', ';', ':']:
        return avg_char_delay * random.uniform(1.5, 2.5) # Medium pause for clauses
    elif char.isupper():
        return avg_char_delay * random.uniform(1.2, 1.8)  # Capital letters take slightly longer (Shift key)
    elif char.isspace():
        return avg_char_delay * random.uniform(0.8, 1.2)  # Spacebar
    else:
        # Standard typing speed for normal characters centered around avg_char_delay * 0.8 to compensate for long pauses
        return avg_char_delay * random.uniform(0.6, 1.0)

def get_typo(char):
    """Returns a plausible typo for a given character based on the QWERTY layout."""
    nearby_keys = {
        'a': ['q', 'w', 's', 'z'], 'b': ['v', 'g', 'h', 'n'],
        'c': ['x', 'd', 'f', 'v'], 'd': ['s', 'e', 'r', 'f', 'c', 'x'],
        'e': ['w', 's', 'd', 'r'], 'f': ['d', 'r', 't', 'g', 'v', 'c'],
        'g': ['f', 't', 'y', 'h', 'b', 'v'], 'h': ['g', 'y', 'u', 'j', 'n', 'b'],
        'i': ['u', 'j', 'k', 'o'], 'j': ['h', 'u', 'i', 'k', 'm', 'n'],
        'k': ['j', 'i', 'o', 'l', 'm'], 'l': ['k', 'o', 'p'],
        'm': ['n', 'j', 'k'], 'n': ['b', 'h', 'j', 'm'],
        'o': ['i', 'k', 'l', 'p'], 'p': ['o', 'l'],
        'q': ['a', 'w'], 'r': ['e', 'd', 'f', 't'],
        's': ['a', 'w', 'e', 'd', 'x', 'z'], 't': ['r', 'f', 'g', 'y'],
        'u': ['y', 'h', 'j', 'i'], 'v': ['c', 'f', 'g', 'b'],
        'w': ['q', 'a', 's', 'e'], 'x': ['z', 's', 'd', 'c'],
        'y': ['t', 'g', 'h', 'u'], 'z': ['a', 's', 'x']
    }
    lower_char = char.lower()
    if lower_char in nearby_keys:
        typo = random.choice(nearby_keys[lower_char])
        return typo.upper() if char.isupper() else typo
    return None

def human_typing(text, error_rate=0.06):
    """
    Types the specified text simulating a human.
    :param text: Text to type
    :param error_rate: Probability of making a typo (0.0 to 1.0)
    """
    sentences_until_stop = random.randint(1, 4)
    # Cap maximum max typing speed in a random between 20 to 30 WPM
    wpm_target = random.uniform(20.0, 30.0)

    for char in text:
        # Check if we should make a long stop based on ending sentences
        if char in ['.', '!', '?']:
            sentences_until_stop -= 1
            if sentences_until_stop <= 0:
                print("\n[Taking a random long pause...]")
                time.sleep(random.uniform(30.0, 120.0))
                sentences_until_stop = random.randint(1, 4)
                wpm_target = random.uniform(20.0, 30.0) # Change WPM slightly after break

        # Randomly decide if we make a realistic typo
        if char.isalpha() and random.random() < error_rate:
            typo = get_typo(char)
            if typo:
                # Type the typo instead
                keyboard.type(typo)
                
                # Human realizes the mistake (reaction time)
                time.sleep(random.uniform(0.15, 0.35))
                
                # Press backspace to correct
                keyboard.press(Key.backspace)
                keyboard.release(Key.backspace)
                
                # Pause briefly after deleting before pressing the correct key
                time.sleep(random.uniform(0.1, 0.25))

        # Type the correct character
        keyboard.type(char)
        
        # Calculate context-aware pause
        delay = get_base_delay(char, wpm_target)
        
        # Add slight global rhythm variation (some bursts are faster, some slower)
        delay *= random.uniform(1, 1.5)
        time.sleep(delay)

if __name__ == "__main__":
    print("Starting in 3 seconds. Focus the target text field...")
    time.sleep(3)
    
    # Sample text to type (you can replace this with any text you want)
    sample_text = ('''
Sweet home alabama, where the skies are so blue. Sweet home alabama, Lord, I'm coming home to you.
In Birmingham they love the governor, boo boo boo. Now we all did what we could do. Now Watergate does not bother me, does your conscience bother you? Tell the truth.
Sweet home alabama, where the skies are so blue. Sweet home alabama, Lord, I'm coming home to you.
Here I come Alabama. Ah, ah, ah, ah. Here I come Alabama. Ah, ah, ah, ah.
In Birmingham they love the governor, boo boo boo. Now we all did what we could do. In Birmingham they love the governor, boo boo boo. Now we all did what we could do.
Sweet home alabama, where the skies are so blue. Sweet home alabama, Lord, I'm coming home to you.
Sweet home alabama, where the skies are so blue. Sweet home alabama, Lord, I'm coming home to you.
                   ''')
                   
    human_typing(sample_text)
    print("\nFinished typing.")
