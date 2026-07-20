from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT_PATH = Path(r"C:\Users\Anmol\Downloads\NEWcandidate-codebase-frontend\Crescendo_Frontend_Assessment_Submission_and_Interview_Prep.docx")
BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
INK = RGBColor(24, 36, 51)
MUTED = RGBColor(89, 98, 107)
LIGHT_BLUE = "E8EEF5"
LIGHT_GRAY = "F2F4F7"


def set_font(run, size=None, color=None, bold=None, italic=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    if size is not None:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def set_cell_shading(cell, fill):
    cell_properties = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    cell_properties.append(shading)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    cell_properties = cell._tc.get_or_add_tcPr()
    cell_margins = cell_properties.first_child_found_in("w:tcMar")
    if cell_margins is None:
        cell_margins = OxmlElement("w:tcMar")
        cell_properties.append(cell_margins)
    for margin_name, margin_value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        margin = cell_margins.find(qn(f"w:{margin_name}"))
        if margin is None:
            margin = OxmlElement(f"w:{margin_name}")
            cell_margins.append(margin)
        margin.set(qn("w:w"), str(margin_value))
        margin.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths):
    table.autofit = False
    table_properties = table._tbl.tblPr
    table_width = table_properties.first_child_found_in("w:tblW")
    table_width.set(qn("w:w"), "9360")
    table_width.set(qn("w:type"), "dxa")
    table_indent = OxmlElement("w:tblInd")
    table_indent.set(qn("w:w"), "120")
    table_indent.set(qn("w:type"), "dxa")
    table_properties.append(table_indent)
    grid = table._tbl.tblGrid
    for grid_column, width in zip(grid.gridCol_lst, widths):
        grid_column.set(qn("w:w"), str(width))
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            cell.width = Inches(width / 1440)
            cell_properties = cell._tc.get_or_add_tcPr()
            cell_width = cell_properties.first_child_found_in("w:tcW")
            cell_width.set(qn("w:w"), str(width))
            cell_width.set(qn("w:type"), "dxa")
            set_cell_margins(cell)


def add_page_field(paragraph):
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    paragraph._p.append(field)


def add_heading(document, text, level=1):
    paragraph = document.add_paragraph(style=f"Heading {level}")
    paragraph.add_run(text)
    return paragraph


def add_body(document, text, bold_prefix=None):
    paragraph = document.add_paragraph(style="Normal")
    if bold_prefix and text.startswith(bold_prefix):
        prefix = paragraph.add_run(bold_prefix)
        set_font(prefix, bold=True)
        remainder = paragraph.add_run(text[len(bold_prefix):])
        set_font(remainder)
    else:
        run = paragraph.add_run(text)
        set_font(run)
    return paragraph


def add_bullet(document, text):
    paragraph = document.add_paragraph(style="List Bullet")
    paragraph.paragraph_format.left_indent = Inches(0.5)
    paragraph.paragraph_format.first_line_indent = Inches(-0.25)
    paragraph.paragraph_format.space_after = Pt(8)
    paragraph.paragraph_format.line_spacing = 1.167
    run = paragraph.add_run(text)
    set_font(run)
    return paragraph


def add_number(document, text):
    paragraph = document.add_paragraph(style="List Number")
    paragraph.paragraph_format.left_indent = Inches(0.5)
    paragraph.paragraph_format.first_line_indent = Inches(-0.25)
    paragraph.paragraph_format.space_after = Pt(8)
    paragraph.paragraph_format.line_spacing = 1.167
    run = paragraph.add_run(text)
    set_font(run)
    return paragraph


def add_question_answer(document, question, answer):
    question_paragraph = document.add_paragraph()
    question_paragraph.paragraph_format.space_before = Pt(10)
    question_paragraph.paragraph_format.space_after = Pt(3)
    question_run = question_paragraph.add_run(f"Question: {question}")
    set_font(question_run, size=11, color=DARK_BLUE, bold=True)
    answer_paragraph = document.add_paragraph()
    answer_paragraph.paragraph_format.space_after = Pt(8)
    answer_run = answer_paragraph.add_run(f"Suggested answer: {answer}")
    set_font(answer_run, size=11, color=INK)


document = Document()
section = document.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.header_distance = Inches(0.492)
section.footer_distance = Inches(0.492)

styles = document.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
normal.font.size = Pt(11)
normal.font.color.rgb = INK
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.10

for style_name, size, color, before, after in (
    ("Heading 1", 16, BLUE, 16, 8),
    ("Heading 2", 13, BLUE, 12, 6),
    ("Heading 3", 12, DARK_BLUE, 8, 4),
):
    style = styles[style_name]
    style.font.name = "Calibri"
    style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = color
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.keep_with_next = True

header = section.header
header_paragraph = header.paragraphs[0]
header_paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
header_run = header_paragraph.add_run("Crescendo Academy | Frontend Assessment")
set_font(header_run, size=9, color=MUTED)

footer = section.footer
footer_paragraph = footer.paragraphs[0]
footer_paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
footer_prefix = footer_paragraph.add_run("Prepared submission notes | Page ")
set_font(footer_prefix, size=9, color=MUTED)
add_page_field(footer_paragraph)

title = document.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.LEFT
title.paragraph_format.space_before = Pt(26)
title.paragraph_format.space_after = Pt(4)
title_run = title.add_run("Crescendo Academy")
set_font(title_run, size=25, color=INK, bold=True)

subtitle = document.add_paragraph()
subtitle.paragraph_format.space_after = Pt(18)
subtitle_run = subtitle.add_run("Frontend Assessment Submission and Interview Preparation")
set_font(subtitle_run, size=14, color=MUTED)

metadata = document.add_table(rows=3, cols=2)
set_table_geometry(metadata, [2700, 6660])
metadata_rows = [
    ("Candidate", "[Your name]"),
    ("Prepared on", date.today().strftime("%d %B %Y")),
    ("Assessment", "Practice Plan Builder - Crescendo Academy"),
]
for row, (label, value) in zip(metadata.rows, metadata_rows):
    set_cell_shading(row.cells[0], LIGHT_GRAY)
    label_run = row.cells[0].paragraphs[0].add_run(label)
    set_font(label_run, size=10.5, color=DARK_BLUE, bold=True)
    value_run = row.cells[1].paragraphs[0].add_run(value)
    set_font(value_run, size=10.5, color=INK)

add_heading(document, "Submission write-up", 1)
add_heading(document, "What I understood", 2)
add_body(document, "The main issue was that every small edit in the Practice Plan Builder saved immediately. This made editing unsafe: a network failure could persist only some changes, instructors received no clear error, and a normal personal-plan edit could unintentionally affect other students.")
add_body(document, "I prioritised safe drafting and saving, private student plans, correct row behaviour and weekly totals, and clear handling of the intentionally flaky API.")

add_heading(document, "What I changed and why", 2)
for item in (
    "Draft-first editing: the modal keeps the last saved plan separate from the working draft. Typing, adding, and deleting affect only the draft until the instructor selects Save.",
    "Clear save states: the UI shows whether there are unsaved changes, disables further editing while a save is in progress, and keeps the full draft visible when a request fails so the instructor can retry.",
    "Whole-plan save: I added a complete-plan save operation because the original one-item endpoints could not meet the all-or-nothing requirement. The mock save either replaces the full plan after success or leaves the stored plan unchanged on failure.",
    "Private plans: editing a student's plan does not call template propagation. A personal plan and a master template are separate concepts.",
    "Stable rows and totals: rows use stable item IDs rather than list indexes, edits use immutable state updates, and the weekly total is calculated from the current draft rather than stored separately.",
):
    add_bullet(document, item)

add_heading(document, "Root causes identified", 2)
for item in (
    "Silent partial saves came from firing separate API requests for each field, add, and delete action while swallowing request errors.",
    "Rows appeared to shift because React keys used array indexes. Deleting a middle row changed the identity of later rows.",
    "The weekly total became stale because it was maintained as separate state and was not updated in every path.",
    "An older value could save because the previous debounced autosave closed over mutable state. Removing autosave and using immutable draft updates removes that race.",
):
    add_bullet(document, item)

add_heading(document, "Assumptions and trade-offs", 2)
add_body(document, "The supplied app did not contain a first-class template, template items, a template-management screen, or enough data to determine whether a student had personalised a template. I did not treat a student's private plan as a template because that would risk repeating the original cross-student data-leak problem.")
add_body(document, "The notes initially contain two statements that can sound contradictory: personal edits must never affect other students, while a template can be pushed to assigned students. I resolved this by making personal edits private and treating template publication as a separate, deliberate action.")

add_heading(document, "Day 2 response", 1)
add_heading(document, "What still holds and what changes", 2)
add_body(document, "The Save/Cancel design still holds because it already separates a student's personal draft from template publication. The student-plan editor does not need a rewrite. The template-apply area does need new UI and backend contracts because it must support a subset of students and warn before overwriting personalised plans.")

add_heading(document, "Required data model", 2)
for item in (
    "A first-class template with its own items and a templateVersion that changes when the template is updated.",
    "For each student plan: templateId and lastAppliedTemplateVersion.",
    "A server-owned divergence calculation or hasCustomChanges flag, based on whether the student plan differs from the last template revision applied to it.",
):
    add_bullet(document, item)

add_heading(document, "Proposed apply flow", 2)
for item in (
    "Save a master-template revision.",
    "Select a subset of assigned students using checkboxes.",
    "Request a preview that identifies selected students whose plans have diverged.",
    "Show an overwrite warning and let the instructor exclude those students or knowingly continue.",
    "Confirm one explicit server-side apply request and show a clear success or failure result.",
):
    add_number(document, item)

add_body(document, "I would add an apply-preview endpoint and a confirmed apply endpoint. Both would take the template version and selected student IDs; the confirmed endpoint would also require acknowledgement for selected divergent students. This keeps the change isolated to the template-management flow.")

add_heading(document, "Validation", 2)
add_body(document, "I ran the production build successfully with npm run build. I also verified the mock API's atomic save behaviour: a successful full-plan save persisted all changes, while a simulated failure left the previous stored plan unchanged.")
add_body(document, "Time spent: [replace with your actual elapsed time before submitting].", bold_prefix="Time spent: ")

document.add_page_break()
add_heading(document, "Interview preparation", 1)
add_body(document, "Use the following answers as a guide, but say them in your own natural words. The interviewer is likely to care more about your reasoning than memorised phrasing.")

interview_questions = [
    ("Why did you remove autosave?", "Autosave made every interaction a separate network request and created the partial-save problem. A draft plus deliberate Save gives the instructor control, makes cancellation meaningful, and lets the application show one clear success or failure outcome."),
    ("How do you guarantee all-or-nothing saving?", "The client alone cannot guarantee that if the backend saves items one by one. I added a whole-plan endpoint in the mock. In a real system the backend would validate the request and replace the plan in a database transaction, ideally with a revision number for concurrency control."),
    ("What happens if a save fails?", "The saved plan stays unchanged and the current draft remains on screen. The UI shows a visible error and the instructor can retry. I avoid closing the modal or resetting the form because that would discard their work."),
    ("What does dirty or unsaved mean in your implementation?", "It means the current draft differs from the last plan successfully loaded or saved. The Save button is enabled only when there is a difference."),
    ("Why did deleting one row make another row look wrong?", "The original component used the array index as the React key. When an item in the middle was deleted, later rows received different indexes, so React could reuse the wrong DOM/input state. Stable item IDs solve that identity problem."),
    ("Why was the weekly total incorrect?", "It was a separate piece of state that was updated in some edit paths but not all, such as deletion. I derive it from the draft items instead, so it always reflects what is rendered."),
    ("What caused the old-value save bug?", "The old code mutated state and used a debounced function that read a captured plan and row index later. A fast subsequent edit could leave the delayed request using an earlier value. Removing autosave and using immutable state transitions avoids that stale closure problem."),
    ("How did you resolve the tension between private plans and templates?", "They are different operations. Editing one student's plan is always private. A template can affect multiple students only through a separate, explicit apply action with a clear target list."),
    ("What would Day 2 require from the data model?", "A real template with a version, plus the last template version applied to each student plan. The server can then identify whether a selected student has made personal changes since the template was applied."),
    ("Would Day 2 require rewriting your Save flow?", "No. The personal-plan Save/Cancel flow remains valid. I would add a separate template preview and apply flow that selects students, reports divergences, asks for confirmation, and then applies the selected template revision."),
    ("What would you test next?", "I would add component tests for editing, Cancel, validation, retry after a failed save, deleting a middle row, and totals. I would add API tests that prove a failed whole-plan save has no side effects, plus end-to-end tests for private plans and the future template-apply confirmation flow."),
]
for question, answer in interview_questions:
    add_question_answer(document, question, answer)

add_heading(document, "Questions I would ask the interviewer", 2)
for item in (
    "Should a personalised student plan be a full copy of the template or an override layer applied on top of the template?",
    "When a template is applied to a diverged student, should all personal changes be overwritten or should the instructor be able to choose individual conflicts?",
    "How should concurrent edits by two instructors be handled: locking, revisions, or a conflict-resolution screen?",
    "Is there an audit/history requirement for template publications and student-plan changes?",
):
    add_bullet(document, item)

document.core_properties.title = "Crescendo Academy Frontend Assessment Submission and Interview Preparation"
document.core_properties.subject = "Practice Plan Builder assessment notes"
document.core_properties.author = "[Your name]"
document.save(OUTPUT_PATH)
print(OUTPUT_PATH)
