#!/usr/bin/env python3
"""
Main entry point for the project-manager CLI tool.
"""

import argparse
from .core import ProjectManagerApp


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        prog='project-mgr', 
        description='CLI for managing projects and apps.'
    )
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Startproject command
    startproject_parser = subparsers.add_parser('startproject', help='Create a new project')
    startproject_parser.add_argument('project_name', help='The name of the project to create')

    # Createapp command
    createapp_parser = subparsers.add_parser('createapp', help='Create a new app structure')
    createapp_parser.add_argument('app_name', help='The name of the app to create')
    createapp_parser.add_argument('--path', help='The path where the app should be created', default=None)

    args = parser.parse_args()

    app = ProjectManagerApp()

    if args.command == 'startproject':
        app.do_startproject(f"{args.project_name}")
    elif args.command == 'createapp':
        path_arg = f" --path {args.path}" if args.path else ""
        app.do_createapp(f"{args.app_name}{path_arg}")
    else:
        # Start interactive mode if no command is provided
        app.cmdloop()


if __name__ == '__main__':
    main()