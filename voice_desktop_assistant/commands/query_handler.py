"""
Query Handler
Handles information queries: web search, Wikipedia lookups, weather.
"""
import random
import urllib.parse
import webbrowser

from utils.logger import logger


class QueryHandler:
    """Handles search and information retrieval queries."""

    # ------------------------------------------------------------------
    # Web Search
    # ------------------------------------------------------------------

    def search_web(self, text: str) -> str:
        """
        Extract query from text and open a Google search in the browser.

        Args:
            text: Raw user command (e.g. 'search for python tutorials').

        Returns:
            Confirmation string.
        """
        query = self._extract_query(text, trigger_words=["search", "google", "find", "look up", "search for", "browse"])
        if not query:
            return "What would you like me to search for?"

        encoded = urllib.parse.quote(query)
        url = f"https://www.google.com/search?q={encoded}"
        webbrowser.open(url)
        logger.info(f"Web search opened: {url}")
        return f"Searching for '{query}' on Google."

    # ------------------------------------------------------------------
    # Wikipedia
    # ------------------------------------------------------------------

    def search_wikipedia(self, text: str) -> str:
        """
        Fetch a short Wikipedia summary for the extracted topic.

        Args:
            text: Raw user command (e.g. 'tell me about black holes').

        Returns:
            Wikipedia summary or error message.
        """
        try:
            import wikipedia  # type: ignore
        except ImportError:
            return "Wikipedia search requires the 'wikipedia' package. Run: pip install wikipedia"

        query = self._extract_query(
            text,
            trigger_words=["wikipedia", "tell me about", "what is", "who is", "explain", "define"],
        )
        if not query:
            return "What topic would you like me to look up?"

        try:
            wikipedia.set_lang("en")
            summary = wikipedia.summary(query, sentences=2, auto_suggest=True)
            logger.info(f"Wikipedia result for '{query}': {summary[:60]}…")
            return summary
        except wikipedia.exceptions.DisambiguationError as e:
            option = e.options[0] if e.options else query
            try:
                summary = wikipedia.summary(option, sentences=2)
                return summary
            except Exception:
                return f"Found multiple results for '{query}'. Try being more specific."
        except wikipedia.exceptions.PageError:
            return f"Sorry, I couldn't find a Wikipedia page for '{query}'."
        except Exception as e:
            logger.error(f"Wikipedia lookup failed: {e}")
            return "I encountered an error while searching Wikipedia."

    # ------------------------------------------------------------------
    # Weather (via wttr.in — no API key needed)
    # ------------------------------------------------------------------

    def get_weather(self, text: str) -> str:
        """
        Fetch current weather for a location using wttr.in.
        Opens the browser if a specific location is mentioned,
        otherwise uses the machine's detected location.

        Args:
            text: Raw user command (e.g. 'weather in london').

        Returns:
            Weather description or opens browser.
        """
        try:
            import requests  # type: ignore

            location = self._extract_location(text)
            loc_param = urllib.parse.quote(location) if location else ""
            url = f"https://wttr.in/{loc_param}?format=3"

            response = requests.get(url, timeout=5)
            response.raise_for_status()
            weather = response.text.strip()
            logger.info(f"Weather: {weather}")
            return weather
        except Exception as e:
            logger.warning(f"Weather fetch failed: {e}")
            webbrowser.open("https://wttr.in")
            return "I couldn't fetch the weather directly. Opening your browser."

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _extract_query(self, text: str, trigger_words: list[str]) -> str:
        """Remove trigger words from the front of text to get the raw query."""
        text_lower = text.lower()
        for trigger in sorted(trigger_words, key=len, reverse=True):
            if trigger in text_lower:
                idx = text_lower.index(trigger) + len(trigger)
                return text[idx:].strip()
        return text.strip()

    def _extract_location(self, text: str) -> str | None:
        """Extract a location from phrases like 'weather in London'."""
        for prep in ["in", "for", "at"]:
            marker = f" {prep} "
            if marker in text.lower():
                idx = text.lower().index(marker) + len(marker)
                return text[idx:].strip()
        return None

    # ------------------------------------------------------------------
    # Jokes (inline — no network needed)
    # ------------------------------------------------------------------

    JOKES = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the developer go broke? Because he used up all his cache!",
        "How many programmers does it take to change a light bulb? None — that's a hardware problem.",
        "What's a computer's favourite snack? Microchips!",
        "Why don't scientists trust atoms? Because they make up everything.",
    ]

    def tell_joke(self) -> str:
        return random.choice(self.JOKES)
