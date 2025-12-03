# Quick Start Guide

## One-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Generate Your Resume
```bash
python generate_resume.py
```

Done! Your `resume.pdf` is ready.

## Making Changes

### To update your resume:

1. **Edit `resume.yaml`** with your information
2. **Run:** `python generate_resume.py`
3. **Done!** Your PDF is regenerated

## Common Commands

```bash
# Generate with default settings (resume.pdf, Letter size)
python generate_resume.py

# Save as different filename
python generate_resume.py --output steven_resume.pdf

# Generate A4 format (for international)
python generate_resume.py --format A4

# Adjust margins
python generate_resume.py --margin "0.75in"

# See all options
python generate_resume.py --help
```

## File Summary

| File | Purpose |
|------|---------|
| `resume.yaml` | Your resume data (EDIT THIS) |
| `resume_template.html` | Professional HTML template with CSS |
| `generate_resume.py` | Script to generate PDF |
| `resume.pdf` | Your generated PDF resume |
| `README.md` | Full documentation |
| `requirements.txt` | Python dependencies |

## Tips

- **Edit only `resume.yaml`** - this contains all your content
- **Keep it simple** - concise bullet points work best
- **Use action verbs** - "Led", "Built", "Designed", "Delivered"
- **Include metrics** - "Led 5-person team", "Increased revenue by 20%"
- **One PDF command** - regenerate instantly after any change

## Need Help?

- Check `README.md` for detailed documentation
- Edit template colors/fonts in `resume_template.html` CSS section
- Run with `--help` flag to see all options

---

Happy resume building! 🚀
