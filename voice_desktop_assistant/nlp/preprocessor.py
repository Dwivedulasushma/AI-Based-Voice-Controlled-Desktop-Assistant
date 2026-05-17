"""
NLP Text Preprocessor
Cleans and normalises raw input text before intent classification.
"""
import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

from utils.logger import logger

# Download required NLTK data on first run
for resource in ("punkt", "stopwords", "wordnet", "omw-1.4"):
    try:
        nltk.data.find(f"tokenizers/{resource}")
    except LookupError:
        nltk.download(resource, quiet=True)


class TextPreprocessor:
    """
    Tokenises, strips noise, and lemmatises input text so the
    intent classifier works on clean, consistent tokens.
    """

    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))
        # Keep interrogative words — they carry intent signal
        self.keep_words = {"what", "who", "where", "when", "why", "how"}
        self.stop_words -= self.keep_words
        logger.debug("TextPreprocessor ready.")

    def clean(self, text: str) -> str:
        """
        Lowercase, strip punctuation, collapse whitespace.

        Args:
            text: Raw input string.

        Returns:
            Cleaned string.
        """
        text = text.lower()
        text = re.sub(r"http\S+|www\.\S+", "", text)          # remove URLs
        text = text.translate(str.maketrans("", "", string.punctuation))
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def tokenize(self, text: str) -> list[str]:
        """Word-tokenise cleaned text."""
        return word_tokenize(text)

    def remove_stopwords(self, tokens: list[str]) -> list[str]:
        """Filter stopwords while preserving intent-bearing words."""
        return [t for t in tokens if t not in self.stop_words]

    def lemmatize(self, tokens: list[str]) -> list[str]:
        """Reduce tokens to their base (lemma) form."""
        return [self.lemmatizer.lemmatize(t) for t in tokens]

    def process(self, text: str) -> list[str]:
        """
        Full preprocessing pipeline: clean → tokenise → remove stopwords → lemmatise.

        Args:
            text: Raw input string.

        Returns:
            List of normalised tokens.
        """
        cleaned = self.clean(text)
        tokens = self.tokenize(cleaned)
        tokens = self.remove_stopwords(tokens)
        tokens = self.lemmatize(tokens)
        logger.debug(f"Preprocessed '{text}' → {tokens}")
        return tokens

    def process_to_string(self, text: str) -> str:
        """Return preprocessed tokens joined back into a single string."""
        return " ".join(self.process(text))
