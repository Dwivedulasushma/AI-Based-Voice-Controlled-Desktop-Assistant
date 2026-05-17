"""
Intent Classifier
Classifies user text into one of the predefined intents from intents.json.
Uses TF-IDF vectorisation + cosine similarity for lightweight, offline classification.
"""
import json
import random
from dataclasses import dataclass

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config.settings import CONFIDENCE_THRESHOLD, INTENTS_FILE
from nlp.preprocessor import TextPreprocessor
from utils.logger import logger


@dataclass
class ClassificationResult:
    """Holds the result of an intent classification."""
    tag: str
    confidence: float
    response: str
    raw_text: str


class IntentClassifier:
    """
    Keyword + TF-IDF hybrid intent classifier.

    Training:
        - Builds one document per intent from its keywords.
        - Fits a TF-IDF vectoriser over all intent documents.
        - At inference, computes cosine similarity and picks the best match.

    Falls back to keyword scanning when TF-IDF confidence is below threshold.
    """

    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.intents: list[dict] = []
        self.vectorizer = TfidfVectorizer()
        self.intent_vectors = None
        self._load_and_train()

    def _load_and_train(self):
        """Load intents.json and fit the TF-IDF model."""
        with open(INTENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.intents = data["intents"]

        # Build one corpus document per intent
        corpus = []
        for intent in self.intents:
            keywords = intent.get("keywords", [])
            doc = " ".join(
                self.preprocessor.process_to_string(kw) for kw in keywords
            )
            corpus.append(doc if doc.strip() else intent["tag"])

        self.intent_vectors = self.vectorizer.fit_transform(corpus)
        logger.info(f"IntentClassifier trained on {len(self.intents)} intents.")

    def classify(self, text: str) -> ClassificationResult:
        """
        Classify text into the best-matching intent.

        Args:
            text: Raw user input string.

        Returns:
            ClassificationResult with tag, confidence, and response.
        """
        processed = self.preprocessor.process_to_string(text)

        # TF-IDF cosine similarity
        user_vec = self.vectorizer.transform([processed])
        similarities = cosine_similarity(user_vec, self.intent_vectors).flatten()

        best_idx = int(np.argmax(similarities))
        best_score = float(similarities[best_idx])

        # Fallback: keyword scan
        if best_score < CONFIDENCE_THRESHOLD:
            best_idx, best_score = self._keyword_fallback(text)

        if best_score < CONFIDENCE_THRESHOLD:
            # Use 'unknown' intent
            unknown = next(
                (i for i in self.intents if i["tag"] == "unknown"),
                self.intents[-1],
            )
            response = random.choice(unknown["responses"])
            return ClassificationResult(
                tag="unknown", confidence=best_score, response=response, raw_text=text
            )

        matched_intent = self.intents[best_idx]
        response = random.choice(matched_intent["responses"])

        logger.info(
            f"Intent: '{matched_intent['tag']}' | confidence: {best_score:.2f}"
        )

        return ClassificationResult(
            tag=matched_intent["tag"],
            confidence=best_score,
            response=response,
            raw_text=text,
        )

    def _keyword_fallback(self, text: str) -> tuple[int, float]:
        """
        Simple keyword overlap scan.

        Returns:
            Tuple of (intent_index, score).
        """
        text_lower = text.lower()
        best_idx, best_score = 0, 0.0

        for idx, intent in enumerate(self.intents):
            if intent["tag"] == "unknown":
                continue
            for kw in intent.get("keywords", []):
                if kw in text_lower:
                    score = len(kw.split()) / max(len(text_lower.split()), 1)
                    if score > best_score:
                        best_score = score
                        best_idx = idx

        logger.debug(
            f"Keyword fallback → intent[{best_idx}] score={best_score:.2f}"
        )
        return best_idx, best_score
