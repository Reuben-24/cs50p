from fpdf import FPDF
from fpdf import Align

def main():
    # Set up the pdf and add as A4 portrait and add a page to add to
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()

    # Add “CS50 Shirtificate” as text at top of the page, centered horizontally
    pdf.set_y(20)
    pdf.set_font("helvetica", style="B", size=40)
    pdf.cell(center=True, text="CS50 Shirtificate")

    # Add the shirt's image centered horizontally
    pdf.image("shirtificate.png", x=Align.C, y=60,w=190)

    # Add user’s name to top of the shirt, in white text.
    pdf.set_y(110)
    pdf.set_text_color(255)
    pdf.set_font("helvetica", style="B", size=40)
    name = input("Name: ").strip().title()
    pdf.cell(center=True, text=name)

    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()
