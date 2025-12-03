# Resume PDF Generator - System Summary

## What We Built

A professional, data-driven resume generation system that lets you maintain your resume as code and regenerate a polished PDF instantly.

## The Three-Layer Architecture

### Layer 1: Data (resume.yaml)
- Your resume content in structured YAML format
- Easy to edit and version control
- Organized by sections: contact, summary, education, experience, skills
- Single source of truth for your resume content

### Layer 2: Presentation (resume_template.html)
- Professional HTML template with embedded CSS
- Jinja2 templating for dynamic content
- Modern, clean design optimized for PDF and ATS compatibility
- Customizable colors, fonts, margins

### Layer 3: Generation (generate_resume.py)
- Python script that combines data + template
- Uses Playwright to render HTML to PDF
- Command-line interface with flexible options
- One command to regenerate

## Key Files

```
cv/
├── resume.yaml              ← EDIT THIS (your data)
├── resume_template.html     ← Customize styling here
├── generate_resume.py       ← Run this to generate PDF
├── resume.pdf               ← OUTPUT (your generated resume)
├── requirements.txt         ← Dependencies
├── README.md                ← Full documentation
├── QUICKSTART.md            ← Quick reference
└── SYSTEM_SUMMARY.md        ← This file
```

## Usage Workflow

```
1. Edit resume.yaml     (Add/update your content)
        ↓
2. Run generate_resume.py (One command)
        ↓
3. Get resume.pdf       (Professional PDF)
```

## Technology Choices

Why HTML + Jinja2 + Playwright over LaTeX or others?

✓ **Data Separation**: Keep content in YAML, presentation in HTML
✓ **Modern CSS**: Full control over layout and styling
✓ **Fast Iteration**: Edit YAML, regenerate in seconds
✓ **Web + PDF**: Can generate both from same source
✓ **No Learning Curve**: HTML/CSS familiar to most developers
✓ **Professional Output**: Playwright uses real browser (Chromium)
✓ **Version Control**: Plain text YAML diff-able

## How to Update Your Resume

### Adding a new job:

```yaml
experience:
  - position: "New Job Title"
    company: "Company Name"
    location: "City, State"
    startDate: "2024"
    endDate: "Present"
    description: |
      Job description here...
    highlights:
      - Achievement 1
      - Achievement 2
```

Then run: `python generate_resume.py`

### Adding a skill:

```yaml
skills:
  - category: "New Category"
    skillList:
      - "Skill 1"
      - "Skill 2"
```

Then run: `python generate_resume.py`

## Customization Examples

### Change colors:
Edit `resume_template.html` CSS:
```css
.section-title {
    color: #your-color-here;
}
```

### Change margins:
```bash
python generate_resume.py --margin "0.75in"
```

### Different paper size:
```bash
python generate_resume.py --format A4
```

### Save with different name:
```bash
python generate_resume.py --output my_resume.pdf
```

## Benefits of This Approach

1. **Version Control**: Git tracks changes to YAML file
2. **No Manual Formatting**: CSS handles all styling
3. **Multiple Outputs**: Can generate HTML, PDF, or Markdown
4. **Rapid Updates**: Regenerate in seconds
5. **Consistency**: Same template ensures professional look
6. **Scalability**: Easy to add new sections or fields
7. **Portability**: YAML is human-readable and portable
8. **ATS-Friendly**: Clean HTML structure, no fancy formatting

## Dependencies

- **Jinja2**: Template rendering (HTML generation)
- **PyYAML**: YAML parsing (read resume.yaml)
- **Playwright**: Browser automation (HTML to PDF)
- **python-docx**: Already installed (for original Word extraction)

All are specified in `requirements.txt` and `pyproject.toml`

## Next Steps (Optional Enhancements)

1. **Add Theme Support**: Load different CSS themes
2. **Export Formats**: Add DOCX, Markdown, or JSON Resume output
3. **CI/CD Integration**: Auto-generate PDF on commit
4. **Multiple Resumes**: Maintain different resume versions (e.g., Software vs Management track)
5. **Cover Letter**: Extend system to generate cover letters too
6. **Analytics**: Track PDF downloads if hosting online

## Troubleshooting Quick Ref

| Problem | Solution |
|---------|----------|
| Import errors | `pip install -r requirements.txt` |
| Playwright errors | `playwright install chromium` |
| YAML errors | Check YAML syntax (common: quotes, indentation) |
| PDF blank | Verify all fields in resume.yaml are filled |
| Layout issues | Adjust `--margin` parameter or edit CSS |
| Special characters | Use safe YAML strings |

## Command Reference

```bash
# Basic usage
python generate_resume.py

# All options
python generate_resume.py \
  --data resume.yaml \
  --template resume_template.html \
  --output resume.pdf \
  --format Letter \
  --margin 0.5in

# Custom examples
python generate_resume.py --output cover_letter.pdf
python generate_resume.py --format A4 --output resume_a4.pdf
python generate_resume.py --margin "1in" --output spacious.pdf
```

## Final Notes

This system gives you:
- **Content**: Stored in simple, portable YAML
- **Presentation**: Professional HTML/CSS template
- **Generation**: One-command PDF creation
- **Flexibility**: Easy to customize and extend
- **Maintainability**: Version control friendly

You can now easily maintain your resume, add accomplishments, update dates, and regenerate a fresh PDF instantly. Perfect for keeping your resume current!

---

**Built with**: Jinja2 + Playwright + Python
**Generated**: 2025-12-03
