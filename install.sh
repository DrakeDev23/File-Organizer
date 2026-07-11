#!/usr/bin/env bash
set -euo pipefail
DEST_DIR="${XDG_BIN_HOME:-$HOME/.local/bin}"
mkdir -p "$DEST_DIR"
cp organizer "$DEST_DIR/organizer"
chmod +x "$DEST_DIR/organizer"
mkdir -p "$HOME/Important"
echo "Created ~/Important for important files"
echo "Installed organizer to $DEST_DIR"
echo "Ensure $DEST_DIR is in your PATH."