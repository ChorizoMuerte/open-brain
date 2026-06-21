---
name: json-canvas
description: Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with Obsidian canvas files or visual note layouts.
---

# JSON Canvas Skill

Source: https://github.com/kepano/obsidian-skills

## Structure

Canvas files (`.canvas`) contain two arrays: `nodes` and `edges`.

```json
{
  "nodes": [],
  "edges": []
}
```

## Node Types

All nodes require: `id` (unique 16-char hex), `type`, `x`, `y`, `width`, `height`.

```json
// Text node
{ "id": "abc123", "type": "text", "text": "## Markdown content\nSupports full markdown.", "x": 0, "y": 0, "width": 300, "height": 200 }

// File node
{ "id": "def456", "type": "file", "file": "3. Resources/AI.md", "x": 400, "y": 0, "width": 300, "height": 200 }

// Link node
{ "id": "ghi789", "type": "link", "url": "https://example.com", "x": 0, "y": 300, "width": 300, "height": 200 }

// Group node
{ "id": "jkl012", "type": "group", "label": "Group Label", "x": -50, "y": -50, "width": 800, "height": 600 }
```

Optional `color` for all nodes: presets `"1"` through `"6"`, or hex `"#ff0000"`.

## Edges

```json
{
  "id": "edge001",
  "fromNode": "abc123",
  "toNode": "def456",
  "fromSide": "right",   // top | right | bottom | left
  "toSide": "left",
  "label": "optional label"
}
```

## Validation Checklist

- All node IDs are unique 16-char hex strings
- All `fromNode`/`toNode` in edges reference existing node IDs
- Required fields match node type
- JSON is valid (use `\n` for newlines in text nodes, not literal backslash-n)
- `width` and `height` are positive numbers
