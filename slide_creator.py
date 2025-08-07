from pptx import Presentation
from pptx.util import Inches

def create_ppt(summary_text, chart_file, output_file='output.pptx'):
    prs = Presentation()

    # Title slide
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = "Board Meeting Slide Deck"
    slide.placeholders[1].text = "Created by AI Agent"

    # Summary slide
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Executive Summary"
    slide.placeholders[1].text = summary_text

    # Chart slide
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "Revenue Chart"
    left = Inches(1)
    top = Inches(2)
    slide.shapes.add_picture(chart_file, left, top, width=Inches(6))

    prs.save(output_file)
