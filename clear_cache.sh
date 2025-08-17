#!/bin/bash

echo "Clearing Manim and Manim-Slides cache..."

# Clear media and slides directories in current project
echo "1. Clearing local media/ and slides/ directories..."
rm -rf media/ slides/

# Clear Manim-Fonts cache
echo "2. Clearing Manim-Fonts cache..."
rm -rf ~/Library/Caches/Manim-Fonts/

# Clear Manim cache
echo "3. Clearing Manim cache..."
rm -rf ~/.cache/manim/
rm -rf ~/Library/Caches/Manim/

# Clear any temporary Manim files
echo "4. Clearing temporary Manim files..."
rm -rf /tmp/manim*
rm -rf /var/folders/*/T/manim*

echo "✅ All caches cleared successfully!"
echo ""
echo "You can now re-render your animations with:"
echo "  manim-slides render <file.py> <ClassName> -ql"