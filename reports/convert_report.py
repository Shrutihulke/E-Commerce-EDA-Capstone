from pathlib import Path
import markdown
from weasyprint import HTML

# Project paths
REPORT_DIR = Path(__file__).parent

md_file = REPORT_DIR / "data-cleaning-report.md"
pdf_file = REPORT_DIR / "data-cleaning-report.pdf"

# Read Markdown
with open(md_file, "r", encoding="utf-8") as file:
    md_content = file.read()

# Convert Markdown to HTML
html_content = markdown.markdown(
    md_content,
    extensions=["tables", "fenced_code"]
)

# Add professional styling
styled_html = f"""
<html>
<head>
<style>
@page {{
    size: A4;
    margin: 20mm;
}}

body {{
    font-family: Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.5;
    color: #333;
}}

h1 {{
    color: #17365D;
    text-align: center;
}}

h2 {{
    color: #1F4E79;
    border-bottom: 1px solid #ccc;
    padding-bottom: 5px;
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

th, td {{
    border: 1px solid #ccc;
    padding: 7px;
    text-align: left;
}}

th {{
    background-color: #D9EAF7;
}}

</style>
</head>
<body>
{html_content}
</body>
</html>
"""

# Generate PDF
HTML(string=styled_html, base_url=str(REPORT_DIR)).write_pdf(pdf_file)

print("PDF generated successfully!")
print("Saved at:", pdf_file.resolve())