#!/bin/bash
# Secure PyPI Upload Script
# This script helps you upload to PyPI without storing tokens in git

echo "🚀 PyPI Upload Helper"
echo "===================="

# Check if dist/ exists
if [ ! -d "dist" ]; then
    echo "❌ No dist/ directory found. Run 'python -m build' first."
    exit 1
fi

# Show available packages
echo "📦 Available packages:"
ls -la dist/

echo ""
echo "Choose upload destination:"
echo "1) TestPyPI (for testing)"
echo "2) PyPI (for production)"
read -p "Enter choice (1 or 2): " choice

case $choice in
    1)
        echo "🧪 Uploading to TestPyPI..."
        python -m twine upload --repository testpypi dist/* --username __token__
        echo "✅ View at: https://test.pypi.org/project/project-manager-cli/"
        ;;
    2)
        echo "🌍 Uploading to PyPI..."
        python -m twine upload dist/* --username __token__
        echo "✅ View at: https://pypi.org/project/project-manager-cli/"
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac