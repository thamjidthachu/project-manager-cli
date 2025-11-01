# Project Manager CLI

A command-line tool for managing projects and apps with Django-like structure.

## Installation

### Method 1: Install from GitHub (Recommended)

```bash
pip install git+https://github.com/thamjidthachu/project-manager-cli.git
```

### Method 2: Install from PyPI (Coming Soon)

```bash
pip install project-manager-cli
```

## Usage

After installation, you can use the `project-mgr` command:

### Quick Start

```bash
# Create a new project
project-mgr startproject myproject

# Create an app within the project
project-mgr createapp myapp

# Start interactive mode
project-mgr
```

### Interactive Mode

Start the interactive CLI:

```bash
project-mgr
```

This will open an interactive shell where you can use commands like:
- `startproject <project_name>` - Create a new project
- `createapp <app_name>` - Create an app structure  
- `create_welcome_template <template_name>` - Create HTML templates
- `list` - List files and directories
- `cd <directory>` - Change directory
- `create <filename>` - Create a new file
- `read <filename>` - Read a file
- `apps` - List created apps
- `q` - Exit

### Direct Commands

You can also run commands directly:

```bash
# Create a new project
project-mgr startproject myproject

# Create an app
project-mgr createapp myapp
project-mgr createapp myapp --path some/path
```

## Features

- 🚀 Create Django-like project structures
- 📁 Manage apps within projects
- 📝 File and directory operations
- 💬 Interactive command-line interface
- 🌐 Template creation for web apps
- 🎯 Cross-platform compatibility

## Example Usage

```bash
# Install the CLI tool
pip install git+https://github.com/thamjidthachu/project-manager-cli.git

# Create a new project called "myblog"
project-mgr startproject myblog

# This creates:
# myblog/
# ├── manage.py
# └── myblog/
#     ├── __init__.py
#     ├── asgi.py
#     ├── settings.py
#     ├── urls.py
#     └── wsgi.py

# Start interactive mode for more operations
project-mgr
```

## Development

For development, clone and install in editable mode:

```bash
git clone https://github.com/thamjidthachu/project-manager-cli.git
cd cli
pip install -e .
```

Install development dependencies:

```bash
pip install -e ".[dev]"
```

### Publishing to PyPI

1. **Build the package**:
   ```bash
   python -m build
   ```

2. **Upload securely** (recommended method):
   ```bash
   # For testing
   python -m twine upload --repository testpypi dist/* --username __token__
   
   # For production
   python -m twine upload dist/* --username __token__
   ```
   
   When prompted, enter your PyPI API token (not stored in git for security).

3. **Or use the helper script**:
   ```bash
   ./upload_to_pypi.sh
   ```

## Requirements

- Python 3.7 or higher
- No external dependencies required

## License

MIT License - see LICENSE.txt for details.

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support

If you encounter any issues or have questions, please open an issue on the [GitHub repository](https://github.com/thamjidthachu/project-manager-cli/issues).
