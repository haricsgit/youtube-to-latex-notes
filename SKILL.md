---
name: youtube-to-latex-notes
description: Getting structured LaTeX notes from YouTube lectures using video frames and transcripts.
license: Apache-2.0
metadata:
  author: "@haricsgit (GitHub)"
  version: "1.0"
---


# YouTube to LaTeX Notes

## Purpose

Convert YouTube lectures into comprehensive, well-structured
LaTeX notes using video frames and transcripts.

## Workflow

1. Obtain the YouTube video URL from the user.
2. Use `scripts/extract_frames.py` to extract relevant video frames.
3. Use `scripts/transcript.py` to generate the transcript.
4. Read and analyze both the extracted frames and transcript.
5. Organize the lecture content into logical topics and sections.
6. Write detailed LaTeX notes based on the available material.

## Output Requirements

- Preserve the lecturer's explanations and terminology.
- Include important equations, definitions and examples.
- Use appropriate LaTeX mathematical environments.
- Include relevant extracted frames where useful.
- Organize content using sections and subsections.
- Generate a complete, compilable `.tex` document.
- Verify compilation and fix LaTeX errors before finishing.

## Important Rules

- Do not invent explanations that are not supported by the source.
- Use both visual information and transcript content.
- Do not silently omit important lecture material.
- Report any transcription or frame extraction failures.
- Keep generated files organized in an output directory.
