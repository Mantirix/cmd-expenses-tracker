"""Contains the definition of the CliUserInterface class."""


class CliUserInterface:
    """Handles everything the user sees and types."""

    def __init__(self, config: dict) -> None:
        """Store the settings this class needs."""
        self._app_name = config["meta"]["app_name"]


    def start(self) -> None:
        """Start the user interface."""
        print(f"Welcome to {self._app_name}!")