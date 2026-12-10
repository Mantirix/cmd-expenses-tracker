#!/bin/bash
# Consolidates the commands used to set up and run the Expense Tracker.

# Folder and file names used below
declare -r SRC_DIR="src"
declare -r CONFIG_FILE="config/app_config.yaml"
declare -r SAMPLE_CONFIG_FILE="config/app_config_sample.yaml"

# Windows (Git Bash) uses "python". Mac and Linux use "python3".
if [[ "$OSTYPE" == "msys"* || "$OSTYPE" == "cygwin"* ]]; then
	declare -r PYTHON="python"
else
	declare -r PYTHON="python3"
fi

# Tools this project needs
declare -r TOOLS="git $PYTHON mysql"


check_tools() {
	echo "Checking for required tools..."
	for tool in $TOOLS
	do
		if command -v "$tool" &> /dev/null; then
			echo "$tool: OK"
		else
			echo "$tool: MISSING"
		fi
	done
}


display_usage() {
	echo
	echo " Usage: bash build.sh [option]"
	echo
	echo " Options:"
	echo "   --checktools            Check that required tools are installed"
	echo "   --install               Install the packages listed in Pipfile"
	echo "   --initialize_database   Drop and recreate the database"
	echo "   --runmain               Run the application"
	echo "   --help                  Show this message"
	echo
}


install() {
	$PYTHON -m pipenv install
}


initialize_database() {
	bash database/initialize_database.sh
}


runmain() {
	if [[ ! -f "$CONFIG_FILE" ]]; then
		echo "Missing $CONFIG_FILE."
		echo "Copy $SAMPLE_CONFIG_FILE to $CONFIG_FILE and add your settings."
		exit 1
	fi
	$PYTHON -m pipenv run python $SRC_DIR/main.py -c $CONFIG_FILE
}


process_arguments() {
	case $1 in
		--checktools) check_tools ;;
		--install) install ;;
		--initialize_database) initialize_database ;;
		--runmain) runmain ;;
		*) display_usage ;;
	esac
}


# Run from this script's folder, wherever it was started from.
cd "$(dirname "$0")"
process_arguments "$1"