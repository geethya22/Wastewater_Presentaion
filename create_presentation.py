from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def add_slide(prs, title, bullet_points=None, img_path=None):
    slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title_shape = slide.shapes.title
    title_shape.text = title

    if bullet_points:
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        for point in bullet_points:
            p = tf.add_paragraph()
            p.text = point
            p.level = 0

    if img_path:
        left = Inches(5.5)
        top = Inches(2)
        width = Inches(4)
        slide.shapes.add_picture(img_path, left, top, width=width)

prs = Presentation()

# Slide 1: Title Slide
title_slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(title_slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "Use of Water Quality Index as a Quantitative Method for Water Quality Analysis of Water Sources"
subtitle.text = "Course: ESW 514: Water and Wastewater Treatment\nMSc Assignment\nPresented by: [Your Name]"

# Slide 2: Introduction to Water Quality
add_slide(prs, "Introduction to Water Quality", [
    "Water quality refers to the chemical, physical, and biological characteristics of water.",
    "Essential for ecosystem health and human consumption.",
    "Water Quality Management (USEPA): Programs for controlling pollution from point and non-point sources.",
    "Key constituents: Suspended solids, Biodegradable organics, Pathogens, and Nutrients (N, P)."
])

# Slide 3: Importance of Water Quality Assessment
add_slide(prs, "Importance of Assessment", [
    "Monitoring safety for drinking and recreation.",
    "Evaluating the efficiency of treatment processes (Ref: ESW 514 Lecture 2).",
    "Identifying pollution trends over time.",
    "Regulatory compliance and policy making (WHO, USEPA standards)."
])

# Slide 4: What is Water Quality Index (WQI)?
add_slide(prs, "What is Water Quality Index (WQI)?", [
    "A single numerical value used to describe overall water quality.",
    "Translates complex scientific data into information understandable by the public and policy makers.",
    "First proposed by Horton (1965) and later refined by Brown et al. (1970).",
    "Uses various parameters to generate a composite score, typically from 0 to 100."
])

# Slide 5: Common Parameters used in WQI
add_slide(prs, "Common Parameters used in WQI", [
    "pH: Measure of acidity/alkalinity (Ideal: 7.0).",
    "Dissolved Oxygen (DO): Vital for aquatic life.",
    "Turbidity: Measure of water clarity.",
    "Biological Oxygen Demand (BOD): Organic pollution indicator.",
    "Total Dissolved Solids (TDS): Concentration of dissolved substances.",
    "Nitrates: Nutrient levels, indicator of agricultural runoff."
])

# Slide 6: Steps for Computing WQI (Weighted Arithmetic Method)
add_slide(prs, "Steps for Computing WQI", [
    "1. Selection of parameters based on the study objective.",
    "2. Assignment of unit weights (Wi) based on standard permissible limits (Si).",
    "3. Calculation of quality rating (Qi) for each parameter.",
    "4. Aggregation of sub-indices to get the final WQI score."
])

# Slide 7: Formulas for WQI Calculation
add_slide(prs, "Formulas for WQI Calculation", [
    "Unit Weight: Wi = K / Si (where K is a proportionality constant).",
    "Quality Rating: Qi = 100 * [(Va - Vi) / (Vs - Vi)]",
    "   - Va = Actual value, Vs = Standard value, Vi = Ideal value.",
    "Overall WQI: Σ(QiWi) / ΣWi",
    "Classification: 0-25 (Excellent), 26-50 (Good), 51-75 (Poor), 76-100 (Very Poor), >100 (Unsuitable)."
])

# Slide 8: Example Analysis
add_slide(prs, "Example: Water Quality Analysis Comparison", [
    "Analysis of three different water sources using the WQI method.",
    "Source A (River): High quality, WQI = 18.",
    "Source B (Groundwater): Fair quality, WQI = 42.",
    "Source C (Urban Lake): Poor quality, WQI = 85.",
    "The graph on the right illustrates the comparative status."
], "wqi_graph.png")

# Slide 9: Advantages of using WQI
add_slide(prs, "Advantages of using WQI", [
    "Simplifies complex data sets for communication.",
    "Enables quick comparison between different water bodies.",
    "Facilitates trend analysis for environmental monitoring.",
    "Helps in prioritizing resources for water management."
])

# Slide 10: Limitations of using WQI
add_slide(prs, "Limitations of using WQI", [
    "Loss of information on specific individual parameters.",
    "Eclipsing: One extremely bad parameter might be masked by others.",
    "Sensitivity to the selection of parameters and standards used.",
    "May not account for emerging contaminants (e.g., microplastics)."
])

# Slide 11: Conclusion and Recommendations
add_slide(prs, "Conclusion and Recommendations", [
    "WQI is a powerful quantitative tool for assessing and communicating water quality.",
    "Essential for managing water resources in the context of urban stormwater and wastewater treatment.",
    "Recommendations:",
    "   - Standardize parameter selection for consistency.",
    "   - Integrate WQI with modern GIS tools for spatial analysis.",
    "   - Regular monitoring is key to sustainable water management."
])

# Slide 12: References
add_slide(prs, "References", [
    "Nanayakkara, N. (2024). ESW 514: Water and Wastewater Treatment Lecture Series. University of Peradeniya.",
    "Brown, R. M., et al. (1970). A Water Quality Index - Do we dare?. Water & Sewage Works.",
    "Horton, R. K. (1965). An index number system for rating water quality. Journal of Water Pollution Control Federation.",
    "WHO (2011). Guidelines for Drinking-water Quality.",
    "CCME (2001). Canadian Water Quality Index 1.0. User's Manual."
])

prs.save('WQI_Presentation.pptx')
print("Presentation created successfully: WQI_Presentation.pptx")
