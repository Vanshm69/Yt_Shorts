# Yt_Shorts

A [Claude Code](https://claude.com/claude-code) skill for making animated YouTube Shorts in code:
flat 2D characters lit inside a colourful 3D world (three.js + Remotion), with no AI video generator.

The skill (`skills/animated-shorts`) walks Claude through:

1. Downloading a reference channel's latest shorts
2. Measuring every frame at 30 fps
3. Writing a numeric style bible
4. Scripting an original, fact-checked story
5. Building and rendering the scene
6. Adding music and sound effects
7. Measuring the render against the references

## Install

The skill must sit at `~/.claude/skills/animated-shorts`, because `SKILL.md` runs its scripts from
that path.

**macOS / Linux**

```bash
git clone https://github.com/Vanshm69/Yt_Shorts.git
mkdir -p ~/.claude/skills
cp -r Yt_Shorts/skills/animated-shorts ~/.claude/skills/
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/Vanshm69/Yt_Shorts.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse Yt_Shorts\skills\animated-shorts "$HOME\.claude\skills\"
```

Start a new Claude Code session afterwards. The skill loads on its own when you ask for an
animated short, or you can call it with `/animated-shorts`.

To install it for one project only, copy the folder into that project's `.claude/skills/` instead.
The script commands in `SKILL.md` still point at `~/.claude/skills/animated-shorts/scripts/`, so
change those paths if you do this.

## Requirements

| Tool | Used for | Install |
|------|----------|---------|
| Python 3 + numpy | `scripts/measure.py` | `pip install numpy` |
| ffmpeg and ffprobe on PATH | measuring, transcribing, audio levels | [ffmpeg.org](https://ffmpeg.org/download.html) |
| yt-dlp | downloading reference shorts | `pip install yt-dlp` |
| faster-whisper | `scripts/transcribe.py` (runs locally on the CPU) | `pip install faster-whisper` |
| Node.js | the Remotion + three.js project that renders the short | [nodejs.org](https://nodejs.org) |

The build step also asks Claude to load the `remotion-official` skill (Remotion's own best-practices
skill) for its three.js section. Install that skill too if you don't have it.

## Using the scripts on their own

```bash
# Measure a folder of shorts, or compare your render with the references
python ~/.claude/skills/animated-shorts/scripts/measure.py refs --out analysis/ref
python ~/.claude/skills/animated-shorts/scripts/measure.py --compare analysis/ref/summary_all.json analysis/mine/summary_all.json

# Transcribe refs/*.mp4 with word timings into analysis/transcripts/
python ~/.claude/skills/animated-shorts/scripts/transcribe.py refs
```

## What's in the folder

```
skills/animated-shorts/
├── SKILL.md                      the method, phase by phase
├── scripts/
│   ├── measure.py                frame-by-frame camera, colour and cut measurements
│   └── transcribe.py             transcripts with word timings, hook and pace stats
└── reference/
    ├── style-bible-template.md   blank numeric style bible
    └── ricksclips3000/           a worked example: measurements, findings, style bible, script formula
```

The skill teaches you to make the same *type* of short as a reference channel, not a copy of it.
Use your own story, characters, art and audio.
