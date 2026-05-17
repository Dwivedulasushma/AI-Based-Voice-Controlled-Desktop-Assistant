"""
Command Handler
Central dispatcher: routes classified intents to the correct action module.
"""
from nlp.intent_classifier import ClassificationResult
from commands.system_commands import SystemCommands
from commands.query_handler import QueryHandler
from utils.logger import logger


class CommandHandler:
    """
    Maps intent tags → action methods.
    Returns a final response string that will be spoken back to the user.
    """

    def __init__(self):
        self.system = SystemCommands()
        self.query = QueryHandler()
        logger.info("CommandHandler ready.")

    def handle(self, result: ClassificationResult) -> str:
        """
        Dispatch a ClassificationResult to the correct handler.

        Args:
            result: Output from IntentClassifier.classify()

        Returns:
            Response string to be spoken.
        """
        tag = result.tag
        text = result.raw_text

        logger.debug(f"Dispatching intent: '{tag}'")

        handlers = {
            "greeting":    self._handle_greeting,
            "farewell":    self._handle_farewell,
            "open_app":    lambda t: self.system.open_application(t),
            "search_web":  lambda t: self.query.search_web(t),
            "time":        lambda _: self.system.get_time(),
            "date":        lambda _: self.system.get_date(),
            "weather":     lambda t: self.query.get_weather(t),
            "system_info": lambda _: self.system.get_system_info(),
            "screenshot":  lambda _: self.system.take_screenshot(),
            "wikipedia":   lambda t: self.query.search_wikipedia(t),
            "volume":      lambda t: self.system.adjust_volume(t),
            "joke":        lambda _: self.query.tell_joke(),
            "unknown":     lambda _: result.response,
        }

        handler = handlers.get(tag)
        if handler:
            try:
                response = handler(text)
                return response if response else result.response
            except Exception as e:
                logger.error(f"Handler error for intent '{tag}': {e}")
                return "Something went wrong while processing that command."
        else:
            logger.warning(f"No handler registered for intent: '{tag}'")
            return result.response

    # ------------------------------------------------------------------
    # Inline handlers
    # ------------------------------------------------------------------

    def _handle_greeting(self, _text: str) -> str:
        from config.settings import ASSISTANT_NAME
        return f"Hello! I'm {ASSISTANT_NAME}. How can I help you today?"

    def _handle_farewell(self, _text: str) -> str:
        return "FAREWELL"   # Sentinel — main loop intercepts this to exit
