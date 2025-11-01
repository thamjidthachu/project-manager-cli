import cmd
import os

class ProjectManagerApp(cmd.Cmd):
    prompt = 'ProjectMngr>>> '
    intro = 'Welcome to ProjectManagerApp. Type "help" for available commands.'

    def __init__(self):
        super().__init__()
        self.current_directory = os.getcwd()

        # Create a folder with the name of the prompt
        self.username = None
        self.project_folder = os.path.join(self.current_directory, 'ProjectFolder')

    def do_startproject(self, line):
        """Create a new project."""
        import argparse
        parser = argparse.ArgumentParser(prog='startproject', description='Create a new project.')
        parser.add_argument('project_name', help='The name of the project to create.')
        args = parser.parse_args(line.split())

        project_name = args.project_name
        project_dir = os.path.join(self.current_directory, project_name)
        os.makedirs(project_dir, exist_ok=True)
        os.makedirs(os.path.join(project_dir, project_name), exist_ok=True)

        # Create manage.py
        with open(os.path.join(project_dir, 'manage.py'), 'w') as f:
            f.write("# manage.py script")

        # Create project files
        files = ['__init__.py', 'asgi.py', 'settings.py', 'urls.py', 'wsgi.py']
        for file in files:
            with open(os.path.join(project_dir, project_name, file), 'w') as f:
                f.write(f"# {file} for {project_name}")

        print(f"Project '{project_name}' created.")

    def do_createapp(self, line):
        """Create an app structure."""
        import argparse
        parser = argparse.ArgumentParser(prog='createapp', description='Create an app structure.')
        parser.add_argument('app_name', help='The name of the app to create.')
        parser.add_argument('--path', help='The path where the app should be created.', default=None)
        args = parser.parse_args(line.split())

        app_name = args.app_name.strip().replace(' ', '_')
        path = args.path

        if path:
            path_dir = os.path.join(self.project_folder, path)
            if not os.path.exists(path_dir):
                print(f"There is no folder with the name '{path}'")
                return
        else:
            path_dir = self.project_folder

        app_dir = os.path.join(path_dir, app_name)
        os.makedirs(app_dir, exist_ok=True)
        os.makedirs(os.path.join(app_dir, 'templates'), exist_ok=True)
        template_path = os.path.join(app_dir, 'templates', 'index.html')
        with open(template_path, 'w') as f:
            f.write(f"<html><body><h1>Welcome to {self.project_folder}</h1>")
            f.write(f"<p>Hello, {input('Enter your username: ')}!</p>")
            f.write("</body></html>")

        print(f"App structure created inside the folder: {app_dir}")

    def do_create_welcome_template(self, template_name):
        """Create a welcome HTML template."""
        templates_dir = os.path.join(self.project_folder, 'templates')
        if not os.path.exists(templates_dir):
            os.makedirs(templates_dir)

        template_path = os.path.join(templates_dir, template_name)
        username = input("Enter your username: ")
        with open(template_path, 'w') as f:
            f.write(f"<html><body><h1>Welcome to {self.project_folder}</h1>")
            f.write(f"<p>Hello, {username}!</p>")
            f.write("</body></html>")

        print(f"Welcome template '{template_name}' created.")

    def do_list(self, line):
        """List files and directories in the current directory."""
        files_and_dirs = os.listdir(self.current_directory)
        for item in files_and_dirs:
            print(item)

    def do_cd(self, directory):
        """Change the current directory."""
        new_dir = os.path.join(self.current_directory, directory)
        if os.path.exists(new_dir) and os.path.isdir(new_dir):
            self.current_directory = new_dir
            print(f"Current directory changed to {self.current_directory}")
        else:
            print(f"Directory '{directory}' does not exist.")

    def do_create(self, filename):
        """Create a new text file in the current directory."""
        file_path = os.path.join(self.current_directory, filename)
        try:
            with open(file_path, 'w') as new_file:
                print(f"File '{filename}' created in {self.current_directory}")
        except Exception as e:
            print(f"Error: {e}")

    def do_read(self, filename):
        """Read the contents of a text file in the current directory."""
        file_path = os.path.join(self.current_directory, filename)
        try:
            with open(file_path, 'r') as existing_file:
                print(existing_file.read())
        except FileNotFoundError:
            print(f"File '{filename}' not found.")
        except Exception as e:
            print(f"Error: {e}")

    def do_apps(self, line):
        """List all created apps."""
        app_record_file = os.path.join(self.project_folder, 'created_apps.txt')
        apps = []
        for root, dirs, files in os.walk(self.project_folder):
            for dir_name in dirs:
                rel_path = os.path.relpath(os.path.join(root, dir_name), self.project_folder)
                # Only include directories that contain app-specific files
                app_files = {'__init__.py', 'admin.py', 'apps.py', 'models.py', 'tests.py', 'views.py'}
                dir_path = os.path.join(self.project_folder, rel_path)
                if app_files.intersection(set(os.listdir(dir_path))):
                    apps.append(rel_path)

        if apps:
            print("Created apps:")
            for app in apps:
                print(f" - {app}")

            with open(app_record_file, 'w') as record_file:
                record_file.write("\n".join(apps))
        else:
            print("No apps created yet.")

    def do_q(self, line):
        """Exit the CLI."""
        return True

    def postcmd(self, stop, line):
        print()  # Add an empty line for better readability
        return stop

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(prog='cli', description='CLI for managing projects and apps.')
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
        app.cmdloop()
