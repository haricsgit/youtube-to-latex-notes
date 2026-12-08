# youtube-to-latex-notes

An AI agent skill that turns English YouTube lectures into LaTeX notes. It combines the video's **transcript** with **frames** taken from the video, so slides, diagrams, and board work can end up in the notes and not just the spoken words.

## How it works

1. **Transcript:** `scripts/transcript.py` gets the lecture's transcript.
2. **Frames:** `scripts/extract_frames.py` pulls frames from the video.
3. **Notes:** the agent reads the transcript and frames, following the instructions in [`SKILL.md`](SKILL.md), and writes the LaTeX notes.

## Repository layout

```
youtube-to-latex-notes/
├── SKILL.md              
├── scripts/
│   ├── extract_frames.py 
│   └── transcript.py    
├── requirements.txt     
├── LICENSE
└── README.md             
```

## Installation

```bash
git clone https://github.com/haricsgit/youtube-to-latex-notes.git
cd youtube-to-latex-notes

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### As an agent skill

Copy or symlink this folder to the place where your agent loads skills from (check your agent's docs for the exact directory). Then ask it something like:

> Make LaTeX notes from this lecture: https://www.youtube.com/watch?v=...

The agent follows `SKILL.md`: it runs the scripts, reads their output, and saves the notes in the directory you ask for.

### Running the scripts on their own

```bash
python scripts/transcript.py --help
python scripts/extract_frames.py --help
```

## Contributing

Issues and pull requests are welcome.

## License

See [LICENSE](LICENSE).
