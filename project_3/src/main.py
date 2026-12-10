"""Entry point for the Expense Tracker application."""

from argparse import ArgumentParser

import yaml

from ui.cli_user_interface import CliUserInterface


def main():
    """Load the configuration file and start the application."""
    args = parse_arguments()
    with open(args.configfile, "r") as f:
        config = yaml.safe_load(f)

    cli_ui = CliUserInterface(config)
    cli_ui.start()


def parse_arguments():
    """Read the config file path from the command line."""
    parser = ArgumentParser(description="Start the Expense Tracker.")
    parser.add_argument("-c", "--configfile", required=True,
                        help="Path to the YAML configuration file.")
    return parser.parse_args()


if __name__ == "__main__":
    main()