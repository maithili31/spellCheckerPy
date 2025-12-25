from spellchecker import SpellChecker

class SpellCheckApp:
    def __init__(self):
        self.spell = SpellChecker()

    def check_text(self, text):
        words = text.split()
        misspelled = self.spell.unknown(words)
        corrections = {word: self.spell.candidates(word) for word in misspelled}
        return corrections
    
if __name__ == "__main__":
    app = SpellCheckApp()
    text = input("Enter text to check for spelling errors: ")
    corrections = app.check_text(text)
    if not corrections:
        print("No spelling errors found.")
    else:
        for word, candidates in corrections.items():
            print(f"Misspelled word: '{word}' - Possible corrections: {candidates}")