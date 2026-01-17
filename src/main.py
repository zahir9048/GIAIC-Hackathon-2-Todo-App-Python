"""
Entry point for the CLI Todo application.
"""
from .cli import TodoCLI


def main():
    """Main function to run the CLI Todo application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()