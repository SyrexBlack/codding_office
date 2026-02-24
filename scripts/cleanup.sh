#!/usr/bin/env bash
# Cleanup worktrees and state after project completion

set -e

REPO_PATH="${1:-.}"
STATE_DIR="$HOME/.openclaw/workspace/coding-office-state"

echo "🧹 Cleaning up Coding Office..."

# Remove worktrees
for agent in backend-dev frontend-dev devops qa docs; do
    WORKTREE_PATH="/tmp/coding-office-$agent"
    if [ -d "$WORKTREE_PATH" ]; then
        echo "  Removing worktree: $WORKTREE_PATH"
        cd "$REPO_PATH" && git worktree remove --force "$WORKTREE_PATH" 2>/dev/null || true
    fi
done

# Archive state files
if [ -d "$STATE_DIR" ]; then
    TIMESTAMP=$(date +%Y%m%d_%H%M%S)
    ARCHIVE_DIR="$STATE_DIR/archive/$TIMESTAMP"
    mkdir -p "$ARCHIVE_DIR"
    
    echo "  Archiving state files to: $ARCHIVE_DIR"
    mv "$STATE_DIR"/*.json "$ARCHIVE_DIR/" 2>/dev/null || true
fi

echo "✅ Cleanup complete!"
