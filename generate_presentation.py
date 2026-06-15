import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

def create_deck():
    prs = Presentation()
    # Set slide dimensions to 16:9 Widescreen
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # ── COLOR PALETTE ──
    COLOR_BG = RGBColor(250, 249, 246)       # Off-white / light grey `#FAF9F6`
    COLOR_PRIMARY = RGBColor(30, 35, 39)     # Deep charcoal `#1E2327`
    COLOR_ACCENT = RGBColor(29, 158, 117)    # Emerald green `#1D9E75`
    COLOR_MUTED = RGBColor(102, 102, 96)     # Slate grey `#666660`
    COLOR_MINT = RGBColor(225, 245, 238)     # Mint highlight `#E1F5EE`
    COLOR_WHITE = RGBColor(255, 255, 255)
    
    def set_slide_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_BG
        
    def add_base_layout(title_text):
        slide = prs.slides.add_slide(prs.slide_layouts[6]) # blank layout
        set_slide_background(slide)
        
        # Title box
        title_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.5), Inches(11.833), Inches(0.8))
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = "Georgia"
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = COLOR_ACCENT
        
        # Horizontal accent line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(1.3), Inches(11.833), Inches(0.03))
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_ACCENT
        line.line.color.rgb = COLOR_ACCENT
        
        # Footer
        footer_box = slide.shapes.add_textbox(Inches(0.75), Inches(6.9), Inches(11.833), Inches(0.4))
        tf_f = footer_box.text_frame
        tf_f.word_wrap = True
        tf_f.margin_left = tf_f.margin_right = tf_f.margin_top = tf_f.margin_bottom = 0
        p_f = tf_f.paragraphs[0]
        p_f.text = "NutriPlan — Lightweight Static Meal Planner | Technical Architecture & Source Code Breakdown"
        p_f.font.name = "Arial"
        p_f.font.size = Pt(9.5)
        p_f.font.color.rgb = COLOR_MUTED
        
        return slide

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 1: TITLE SLIDE
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide1)
    
    # Elegant decorative vertical border band
    accent_band = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.5), Inches(0.12), Inches(6.5))
    accent_band.fill.solid()
    accent_band.fill.fore_color.rgb = COLOR_ACCENT
    accent_band.line.color.rgb = COLOR_ACCENT
    
    # Title & Subtitle box
    title_box = slide1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.0), Inches(4.5))
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_right = tf1.margin_top = tf1.margin_bottom = 0
    
    # Main Title
    p1 = tf1.paragraphs[0]
    p1.text = "NutriPlan — Fitness & Diet Suite"
    p1.font.name = "Georgia"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_ACCENT
    p1.space_after = Pt(20)
    
    # Subtitle
    p2 = tf1.add_paragraph()
    p2.text = "Comprehensive Source Code & Architecture Walkthrough"
    p2.font.name = "Arial"
    p2.font.size = Pt(20)
    p2.font.color.rgb = COLOR_PRIMARY
    p2.space_after = Pt(12)
    
    # Description
    p3 = tf1.add_paragraph()
    p3.text = "An in-depth analysis of a zero-backend, client-side static application leveraging vanilla HTML5, CSS variables, and modern ES6 JavaScript for nutrition calculations and state tracking."
    p3.font.name = "Arial"
    p3.font.size = Pt(14)
    p3.font.color.rgb = COLOR_MUTED
    p3.space_after = Pt(36)
    
    # Link
    p4 = tf1.add_paragraph()
    p4.text = "Live App: https://clouds-3.github.io/NutriPlan-Fitness/"
    p4.font.name = "Arial"
    p4.font.size = Pt(12)
    p4.font.bold = True
    p4.font.color.rgb = COLOR_ACCENT

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 2: PROJECT OVERVIEW & PHILOSOPHY
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide2 = add_base_layout("Project Overview & Philosophy")
    
    # Left Column - Core Philosophy
    left_box = slide2.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf2_l = left_box.text_frame
    tf2_l.word_wrap = True
    tf2_l.margin_left = tf2_l.margin_right = tf2_l.margin_top = tf2_l.margin_bottom = 0
    
    h_l = tf2_l.paragraphs[0]
    h_l.text = "Why Client-Side Only?"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    bullets_l = [
        ("Zero Hosting Costs:", " Standard static hosts like GitHub Pages or Vercel deploy the code globally for free. No server infrastructure, database instances, or API gateways to run or configure."),
        ("Maximum Performance:", " Since all logic (calculating BMR/TDEE, matching ingredients, and portion scaling) executes directly in the user's browser, there are no network latencies or slow server round-trips."),
        ("Strict User Privacy:", " Zero login requirements. User metrics, fitness goals, generated meal lists, and shopping progress are stored entirely in client-side storage mechanisms. No user data ever leaves the local machine."),
        ("Zero Maintenance Overhead:", " No backend API to keep secure, database migrations to write, or runtime engines (Node, Python, Go) to keep updated.")
    ]
    
    for title, desc in bullets_l:
        p = tf2_l.add_paragraph()
        p.space_after = Pt(10)
        p.level = 0
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - App Features
    right_box = slide2.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf2_r = right_box.text_frame
    tf2_r.word_wrap = True
    tf2_r.margin_left = tf2_r.margin_right = tf2_r.margin_top = tf2_r.margin_bottom = 0
    
    h_r = tf2_r.paragraphs[0]
    h_r.text = "Key Functional Value"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    bullets_r = [
        ("Personalized Portions:", " Allows user to generate meal plans matching 6 diets (Balanced, Keto, Mediterranean, Paleo, Vegan, Vegetarian) and automatically scales calorie/macronutrient values to exact weight targets."),
        ("Interactive Shopping Checklist:", " Consolidates ingredients from generated meals, lists them by category, and updates shopping progress bar in real-time."),
        ("Interactive Calorie Targets:", " Connects biological details (sex, age, weight, height) and physical activity levels directly to calculated daily calorie target results."),
        ("Responsive Layout & Dark Mode:", " Optimized with widescreen layouts, settings for dark/light themes, custom accent colors, and print templates.")
    ]
    
    for title, desc in bullets_r:
        p = tf2_r.add_paragraph()
        p.space_after = Pt(10)
        p.level = 0
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 3: CORE TECHNOLOGY STACK
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide3 = add_base_layout("Core Technology Stack")
    
    # Left Column - Technology Pillars
    left_box = slide3.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf3_l = left_box.text_frame
    tf3_l.word_wrap = True
    tf3_l.margin_left = tf3_l.margin_right = tf3_l.margin_top = tf3_l.margin_bottom = 0
    
    h_l = tf3_l.paragraphs[0]
    h_l.text = "Architecture Details"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    techs = [
        ("HTML5 Structure:", " Standard, semantic elements for fast loading and search engine friendliness, ensuring accessibility without JavaScript overhead."),
        ("CSS3 Styling & Variables:", " Custom styling sheets loaded globally via `common.css`. Native CSS Custom Properties (Variables) control the layout (e.g. `--green`, `--bg`, `--text`), enabling dark mode transitions."),
        ("ES6 JavaScript Modules:", " Local client scripts control interactivity. Features include ES6 string templates, dynamic arrays, sessionStorage/localStorage hooks, and Math methods for calorie calculations."),
        ("No Packaging / Bundlers:", " Zero Webpack, Vite, npm, or Babel configurations required. The raw assets are directly parsed by browsers, simplifying local development.")
    ]
    
    for title, desc in techs:
        p = tf3_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Data Storage Architecture
    right_box = slide3.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf3_r = right_box.text_frame
    tf3_r.word_wrap = True
    tf3_r.margin_left = tf3_r.margin_right = tf3_r.margin_top = tf3_r.margin_bottom = 0
    
    h_r = tf3_r.paragraphs[0]
    h_r.text = "Client-Side State Storage"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    storages = [
        ("sessionStorage (Plan State):", " Tracks generated daily meals (`nutriplan_plan`) and user configurations (`nutriplan_meta`). Persists across tabs during the session and expires when the window is closed."),
        ("localStorage (Preferences & Settings):", " Retains long-term settings: dark mode toggle (`nutriplan_dark`), chosen accent theme values (`nutriplan_accent`), measurement systems (`nutriplan_unit`), and shopping item states (`nutriplan_checked`)."),
        ("Mifflin-St Jeor Calculator State:", " Suggested calorie values are passed via `nutriplan_suggested_cal` to populate the planner dynamically upon redirect."),
        ("Zero API Dependency:", " Data retrieval is instant, preventing database queries or downtime risk.")
    ]
    
    for title, desc in storages:
        p = tf3_r.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 4: CODEBASE DIRECTORY MAP
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide4 = add_base_layout("Codebase Directory Map")
    
    # Left Column - File Lists
    left_box = slide4.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf4_l = left_box.text_frame
    tf4_l.word_wrap = True
    tf4_l.margin_left = tf4_l.margin_right = tf4_l.margin_top = tf4_l.margin_bottom = 0
    
    h_l = tf4_l.paragraphs[0]
    h_l.text = "Functional Modules"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    files_l = [
        ("index.html (Planner Portal):", " Standard user form for diet style selections, calorie inputs, and portion display cards."),
        ("calories.html (Calorie Calc):", " Forms for biological sex, age, weight, and height calculations using standardized equations."),
        ("grocery.html (Shopping list):", " Consolidation board showing items grouped into structured categories."),
        ("weekly.html (Weekly grid):", " 7-day layout mapping out meals with macro estimations and totals.")
    ]
    
    for title, desc in files_l:
        p = tf4_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - System Engines
    right_box = slide4.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf4_r = right_box.text_frame
    tf4_r.word_wrap = True
    tf4_r.margin_left = tf4_r.margin_right = tf4_r.margin_top = tf4_r.margin_bottom = 0
    
    h_r = tf4_r.paragraphs[0]
    h_r.text = "System Engines"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    files_r = [
        ("data.js (Logic Core):", " Houses the central meal recipes database (`mealDB`), active meal slots layout maps, and parsing algorithms."),
        ("common.css (Design System):", " Responsive design variables, font rules, reset files, and button style standards."),
        ("print.html (Print Engine):", " Renders paper plan previews and handles media print queries to export clean PDF documents."),
        ("dark.html (Settings page):", " Interface settings for toggling dark theme, custom accent styles, and metric conversions.")
    ]
    
    for title, desc in files_r:
        p = tf4_r.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 5: CODBASE DEEP DIVE: DATA & ENGINE (data.js)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide5 = add_base_layout("Data & Engine Deep Dive (data.js)")
    
    # Left Column - Core Data Structure
    left_box = slide5.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf5_l = left_box.text_frame
    tf5_l.word_wrap = True
    tf5_l.margin_left = tf5_l.margin_right = tf5_l.margin_top = tf5_l.margin_bottom = 0
    
    h_l = tf5_l.paragraphs[0]
    h_l.text = "Central Database: mealDB"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Structure Layout:", " Nested database with 6 diet categories, mapping each to specific meal slots (Breakfast, Morning snack, Lunch, Afternoon snack, Dinner)."),
        ("Detailed Attributes:", " Each recipe item contains the name, detail description, standard calories, carbs (g), protein (g), fat (g), and full ingredient strings."),
        ("Meal Slot Maps (`mealSlots`):", " Controls the daily meal configurations by returning specific slot arrays (e.g. 3 meals -> [Breakfast, Lunch, Dinner]; 4 meals -> [Breakfast, Lunch, Afternoon snack, Dinner])."),
        ("Macro Percent Mappings (`macroPcts`):", " Hardcoded macronutrient splits based on target diets (Keto: 5% carb/25% prot/70% fat; Vegan: 60% carb/15% prot/25% fat; Balanced: 50% carb/25% prot/25% fat).")
    ]
    
    for title, desc in desc_l:
        p = tf5_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Shared Utils
    right_box = slide5.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf5_r = right_box.text_frame
    tf5_r.word_wrap = True
    tf5_r.margin_left = tf5_r.margin_right = tf5_r.margin_top = tf5_r.margin_bottom = 0
    
    h_r = tf5_r.paragraphs[0]
    h_r.text = "Global Utility Functions"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("`renderNav(activePage)`:", " Re-renders the site header on page load, injecting appropriate HTML list anchors with `.active` style states dynamically, avoiding code duplication across 6 static pages."),
        ("`categorizeIngredient(item)`:", " A substring matching engine matching strings against arrays in `ingredientCategories` (Produce, Protein, Dairy, Pantry), returning 'Pantry' as fallback."),
        ("`savePlan()` & `loadPlan()`:", " Wraps data transfers for sessionStorage to store the current meal plan and active menu selection metadata safely."),
        ("Startup Auto-Themes IIFE:", " Evaluates localStorage flags on page load to apply dark class states and set RGB variables dynamically.")
    ]
    
    for title, desc in desc_r:
        p = tf5_r.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 6: PORTION SCALING ALGORITHM
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide6 = add_base_layout("Portion Scaling Algorithm")
    
    # Left Column - Scaling Logic & Math
    left_box = slide6.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf6_l = left_box.text_frame
    tf6_l.word_wrap = True
    tf6_l.margin_left = tf6_l.margin_right = tf6_l.margin_top = tf6_l.margin_bottom = 0
    
    h_l = tf6_l.paragraphs[0]
    h_l.text = "The Scaling Model"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Portion Division:", " The overall daily target calories inputted by the user is divided equally across the selected meal slots: `perMeal = Math.round(calGoal / slots.length)`."),
        ("Random Pool Matching:", " Selecting a recipe from the active diet pool for that slot. If the slot is empty, the system falls back to the 'Balanced' category to prevent crashes."),
        ("Calculation of Scale Factor:", " Determines the multiplier for portion scaling: `scale = perMeal / base.calories`."),
        ("Proportional Adjustments:", " Scales calories and macronutrient weights (g) proportionally: `calories = Math.round(base.calories * scale)`, `carbs = Math.round(base.carbs * scale)`, etc.")
    ]
    
    for title, desc in desc_l:
        p = tf6_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Code Implementation Highlight
    right_box = slide6.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf6_r = right_box.text_frame
    tf6_r.word_wrap = True
    tf6_r.margin_left = tf6_r.margin_right = tf6_r.margin_top = tf6_r.margin_bottom = 0
    
    h_r = tf6_r.paragraphs[0]
    h_r.text = "JavaScript Function Implementation"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    # Custom Styled Code Block panel
    code_bg = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.983), Inches(2.3), Inches(5.6), Inches(3.8))
    code_bg.fill.solid()
    code_bg.fill.fore_color.rgb = COLOR_MINT
    code_bg.line.color.rgb = COLOR_ACCENT
    code_bg.line.width = Pt(1)
    
    code_box = slide6.shapes.add_textbox(Inches(7.133), Inches(2.45), Inches(5.3), Inches(3.5))
    tf_c = code_box.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = tf_c.margin_top = tf_c.margin_bottom = 0
    
    code_lines = [
        "function generatePlan(diet, calGoal, slotCount) {",
        "  const slots = mealSlots[slotCount];",
        "  const dietData = mealDB[diet] || mealDB['Balanced'];",
        "  const perMeal = Math.round(calGoal / slots.length);",
        "  return slots.map(slot => {",
        "    const pool = dietData[slot] || fallback[slot];",
        "    const base = pool[Math.floor(Math.random()*pool.length)];",
        "    const scale = perMeal / base.calories;",
        "    return {",
        "      type: slot, name: base.name,",
        "      calories: Math.round(base.calories * scale),",
        "      carbs: Math.round(base.carbs * scale),",
        "      protein: Math.round(base.protein * scale),",
        "      fat: Math.round(base.fat * scale)",
        "    };",
        "  });",
        "}"
    ]
    
    for i, line in enumerate(code_lines):
        p = tf_c.paragraphs[0] if i == 0 else tf_c.add_paragraph()
        p.text = line
        p.font.name = "Consolas"
        p.font.size = Pt(10.5)
        p.font.color.rgb = COLOR_PRIMARY
        indent = len(line) - len(line.lstrip())
        p.level = 0
        p.space_after = Pt(2)

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 7: CALORIE & METABOLIC CALCULATOR (calories.html)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide7 = add_base_layout("Calorie & Metabolic Calculator")
    
    # Left Column - Scientific Formula
    left_box = slide7.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf7_l = left_box.text_frame
    tf7_l.word_wrap = True
    tf7_l.margin_left = tf7_l.margin_right = tf7_l.margin_top = tf7_l.margin_bottom = 0
    
    h_l = tf7_l.paragraphs[0]
    h_l.text = "The Mifflin-St Jeor Engine"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Mifflin-St Jeor Equation:", " Calculates Basal Metabolic Rate (BMR) representing resting metabolism:"),
        ("• Men:", " BMR = (10 * Weight_kg) + (6.25 * Height_cm) - (5 * Age_yrs) + 5"),
        ("• Women:", " BMR = (10 * Weight_kg) + (6.25 * Height_cm) - (5 * Age_yrs) - 161"),
        ("Activity Multipliers (TDEE):", " Multiplies BMR based on active levels:"),
        ("• Sedentary (desk job):", " TDEE = BMR * 1.2"),
        ("• Light (1-3 days/wk):", " TDEE = BMR * 1.375"),
        ("• Moderate (3-5 days/wk):", " TDEE = BMR * 1.55"),
        ("• Active (6-7 days/wk):", " TDEE = BMR * 1.725"),
        ("• Extreme (athlete/heavy labor):", " TDEE = BMR * 1.9")
    ]
    
    for title, desc in desc_l:
        p = tf7_l.add_paragraph()
        p.space_after = Pt(5)
        run_title = p.add_run()
        run_title.text = title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT if "•" in title else COLOR_PRIMARY
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Goal Target Calculations
    right_box = slide7.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf7_r = right_box.text_frame
    tf7_r.word_wrap = True
    tf7_r.margin_left = tf7_r.margin_right = tf7_r.margin_top = tf7_r.margin_bottom = 0
    
    h_r = tf7_r.paragraphs[0]
    h_r.text = "Goal Target Calculations"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("Lose Weight (Cut):", " Sets target to a 20% deficit (`TDEE * 0.80`) for sustainable, healthy weight loss (~0.5kg/week)."),
        ("Maintain Weight:", " Matches target to Calculated Daily Energy Expenditure (TDEE)."),
        ("Gain Muscle (Bulk):", " Sets target to a 10% surplus (`TDEE * 1.10`) to support muscle growth while minimizing fat storage."),
        ("Macronutrient Allocation:", " Recommended target splits:"),
        ("• Carbohydrates:", " Allocated at 45% (Calculated: `Target * 0.45 / 4` grams)."),
        ("• Protein:", " Allocated at 25% (Calculated: `Target * 0.25 / 4` grams)."),
        ("• Fat:", " Allocated at 30% (Calculated: `Target * 0.30 / 9` grams)."),
        ("Shared State Integration:", " Writes suggested target value to `sessionStorage.getItem('nutriplan_suggested_cal')` before redirecting the page.")
    ]
    
    for title, desc in desc_r:
        p = tf7_r.add_paragraph()
        p.space_after = Pt(5)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT if "•" in title else COLOR_PRIMARY
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 8: INGREDIENTS CONSOLIDATOR (grocery.html)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide8 = add_base_layout("Ingredients Consolidator & Shopping List")
    
    # Left Column - Parser & Set Consolidation
    left_box = slide8.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf8_l = left_box.text_frame
    tf8_l.word_wrap = True
    tf8_l.margin_left = tf8_l.margin_right = tf8_l.margin_top = tf8_l.margin_bottom = 0
    
    h_l = tf8_l.paragraphs[0]
    h_l.text = "Consolidation Logic"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Ingredient Aggregation:", " Iterates through the stored list, parsing the `.ingredients` array from each meal object."),
        ("Duplicate Prevention:", " Uses a JavaScript `Set` data structure for each categorized list to filter out duplicate items."),
        ("Categorization Mapping:", " Leverages `categorizeIngredient(ing)` from `data.js` to automatically sort ingredients into Produce, Protein, Dairy, or Pantry based on keyword matching."),
        ("Interactive Rendering:", " Iterates over category list outputs to dynamically update UI cards.")
    ]
    
    for title, desc in desc_l:
        p = tf8_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - State & Progress Tracker
    right_box = slide8.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf8_r = right_box.text_frame
    tf8_r.word_wrap = True
    tf8_r.margin_left = tf8_r.margin_right = tf8_r.margin_top = tf8_r.margin_bottom = 0
    
    h_r = tf8_r.paragraphs[0]
    h_r.text = "Checklist State & Progress"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("Checked Item State Persistence:", " Checked item state is saved in `localStorage.setItem('nutriplan_checked', ...)` under category keys (e.g. `Produce:Broccoli: true`)."),
        ("Real-time UI Syncing:", " Toggle interactions add or remove checked states, toggling the `.checked` class in HTML to update layout opacity and apply line-through styling dynamically."),
        ("Percentage Progress Tracker:", " Calculates overall shopping completion percentage:"),
        ("• Formula:", " `done = allItems.filter(i => checkedItems[i]).length`"),
        ("• Percentage:", " `pct = Math.round((done / allItems.length) * 100)`"),
        ("• UI Response:", " Updates the progress bar percentage text and scales the green progress track bar width instantly.")
    ]
    
    for title, desc in desc_r:
        p = tf8_r.add_paragraph()
        p.space_after = Pt(5)
        run_title = p.add_run()
        run_title.text = "• " + title if "•" not in title else title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT if "•" in title else COLOR_PRIMARY
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 9: WEEKLY SCHEDULE GENERATOR (weekly.html)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide9 = add_base_layout("Weekly Schedule Generator")
    
    # Left Column - Dynamic Week Grid
    left_box = slide9.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf9_l = left_box.text_frame
    tf9_l.word_wrap = True
    tf9_l.margin_left = tf9_l.margin_right = tf9_l.margin_top = tf9_l.margin_bottom = 0
    
    h_l = tf9_l.paragraphs[0]
    h_l.text = "7-Day Schedule Generator"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Dynamic 7-Day Grid:", " Loops through the week starting from Monday to output a complete weekly schedule block in one generation click."),
        ("Portion Scale Execution:", " Runs the portion generation engine (`generatePlan`) independently for each day using chosen diet configurations and calorie targets."),
        ("Accordion Expand-Collapse Toggle:", " Each day block renders collapsed to keep visual layout clean. Clicking a day header toggles the `.collapsed` CSS class to reveal meals."),
        ("Date Utility Mapping:", " Computes correct calendar dates dynamically. If a rendered day matches the current system date, it applies a highlighting 'Today' badge.")
    ]
    
    for title, desc in desc_l:
        p = tf9_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Weekly Aggregated Summary
    right_box = slide9.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf9_r = right_box.text_frame
    tf9_r.word_wrap = True
    tf9_r.margin_left = tf9_r.margin_right = tf9_r.margin_top = tf9_r.margin_bottom = 0
    
    h_r = tf9_r.paragraphs[0]
    h_r.text = "Weekly Summary & Averages"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("Total Weekly Calories:", " Aggregates calories across all 7 days to calculate total weekly intake."),
        ("Average Daily Calories:", " Computes average daily calorie count: `Math.round(totalCals / 7)`."),
        ("Average Daily Carbs:", " Calculates average daily carbohydrate grams: `Math.round(totalCarb / 7)`."),
        ("Average Daily Protein:", " Calculates average daily protein grams: `Math.round(totalProt / 7)`."),
        ("Average Daily Fat:", " Calculates average daily fat grams: `Math.round(totalFat / 7)`."),
        ("User Interaction Flow:", " Displays dynamic summary metrics at the bottom to provide a quick fitness summary.")
    ]
    
    for title, desc in desc_r:
        p = tf9_r.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 10: PRINT ENGINE & SETTINGS SYSTEM
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide10 = add_base_layout("Print Engine & Settings System")
    
    # Left Column - Print Engine
    left_box = slide10.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf10_l = left_box.text_frame
    tf10_l.word_wrap = True
    tf10_l.margin_left = tf10_l.margin_right = tf10_l.margin_top = tf10_l.margin_bottom = 0
    
    h_l = tf10_l.paragraphs[0]
    h_l.text = "Print Engine (print.html)"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Print Options Panel:", " Toggles include meal descriptions, macros, grocery lists, and daily summary totals."),
        ("Interactive Paper Mockup:", " Reflects settings changes instantly on a rendered 'paper canvas' on-screen."),
        ("CSS Print Stylesheet:", " Uses `@media print` directives to optimize printing layouts:"),
        ("• Hide Navigation elements:", " `nav, .options-card, .preview-toolbar, footer { display: none !important; }`"),
        ("• Reset page styling:", " Forces column widths to 100% and resets background color to plain white for clean A4 paper prints.")
    ]
    
    for title, desc in desc_l:
        p = tf10_l.add_paragraph()
        p.space_after = Pt(5)
        run_title = p.add_run()
        run_title.text = "• " + title if "•" not in title else title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT if "•" in title else COLOR_PRIMARY
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Settings Page
    right_box = slide10.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf10_r = right_box.text_frame
    tf10_r.word_wrap = True
    tf10_r.margin_left = tf10_r.margin_right = tf10_r.margin_top = tf10_r.margin_bottom = 0
    
    h_r = tf10_r.paragraphs[0]
    h_r.text = "App Customizer (dark.html)"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("Dark Mode Toggle:", " Adds/removes `.dark` class dynamically to the root HTML node and saves state to `localStorage` under `nutriplan_dark`."),
        ("Color Swatches Panel:", " Allows changing the primary theme color dynamically, saving selection parameters (`color`, `light`) to `nutriplan_accent`."),
        ("Native CSS Theme Variables:", " Changes background/accent properties: `document.documentElement.style.setProperty('--green', color)`."),
        ("Unit System Setting:", " Metric vs Imperial config selection saved under `nutriplan_unit`."),
        ("Browser Notifications:", " Requests notification access via `Notification.requestPermission()` to set morning meal reminders.")
    ]
    
    for title, desc in desc_r:
        p = tf10_r.add_paragraph()
        p.space_after = Pt(8)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 11: DESIGN SYSTEM & UX HIGHLIGHTS
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide11 = add_base_layout("Design System & UX Highlights")
    
    # Left Column - Variables & Colors
    left_box = slide11.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf11_l = left_box.text_frame
    tf11_l.word_wrap = True
    tf11_l.margin_left = tf11_l.margin_right = tf11_l.margin_top = tf11_l.margin_bottom = 0
    
    h_l = tf11_l.paragraphs[0]
    h_l.text = "UI Color Palette & Fonts"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("Base Color System:", " Dark Slate (`#1E2327`) text, soft cream/light grey backgrounds (`#f5f4f0` / `#FAF9F6`), and white surface cards for clean visual hierarchy."),
        ("Primary Emerald Green Accent:", " Hex `#1D9E75` (RGB: `29, 158, 117`) signifies healthy food and nutrition."),
        ("Theme Highlight Box:", " Hex `#E1F5EE` (Mint color) provides soft highlights behind active buttons and badge elements."),
        ("Curated Typography:", " Utilizes Google Fonts api connection:"),
        ("• DM Serif Display:", " Classic serif styling for landing headers, page titles, and calorie numbers."),
        ("• DM Sans:", " Modern geometric sans-serif for forms, settings panels, labels, and text logs.")
    ]
    
    for title, desc in desc_l:
        p = tf11_l.add_paragraph()
        p.space_after = Pt(5)
        run_title = p.add_run()
        run_title.text = "• " + title if "•" not in title else title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT if "•" in title else COLOR_PRIMARY
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Layout & Animations
    right_box = slide11.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf11_r = right_box.text_frame
    tf11_r.word_wrap = True
    tf11_r.margin_left = tf11_r.margin_right = tf11_r.margin_top = tf11_r.margin_bottom = 0
    
    h_r = tf11_r.paragraphs[0]
    h_r.text = "Layout & CSS Polish"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("Responsive CSS Grid Layouts:", " Two-column desktop grid transitions to a single-column layout on viewports below 720px (`@media (max-width: 720px)`)."),
        ("CSS Variables for Dark Mode:", " Root document theme handles dark/light variables seamlessly (e.g. `--bg`, `--surface`, `--text`)."),
        ("Card Entrance Keyframes:", " Uses fadeUp animations with delayed offsets (`animation-delay`) for smooth UI loading:"),
        ("• Keyframes definition:", " `@keyframes fadeUp { from { opacity: 0; transform: translateY(10px); } }`"),
        ("Micro-Interactions & Shadows:", " Clean scale and shadow transition states (`transition: all 0.18s;`) on buttons and cards upon hover.")
    ]
    
    for title, desc in desc_r:
        p = tf11_r.add_paragraph()
        p.space_after = Pt(5)
        run_title = p.add_run()
        run_title.text = "• " + title if "•" not in title else title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(12.5)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT if "•" in title else COLOR_PRIMARY
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(12.5)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    # SLIDE 12: DEPLOYMENT, PERFORMANCE, & ROADMAP
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    slide12 = add_base_layout("Deployment, Performance & Roadmap")
    
    # Left Column - Deployment & Perf
    left_box = slide12.shapes.add_textbox(Inches(0.75), Inches(1.7), Inches(5.6), Inches(4.8))
    tf12_l = left_box.text_frame
    tf12_l.word_wrap = True
    tf12_l.margin_left = tf12_l.margin_right = tf12_l.margin_top = tf12_l.margin_bottom = 0
    
    h_l = tf12_l.paragraphs[0]
    h_l.text = "Hosting & Performance Specs"
    h_l.font.name = "Georgia"
    h_l.font.size = Pt(18)
    h_l.font.bold = True
    h_l.font.color.rgb = COLOR_PRIMARY
    h_l.space_after = Pt(14)
    
    desc_l = [
        ("GitHub Pages Deployment:", " Hosted on a global CDN, requiring zero-maintenance static configuration and providing high uptime."),
        ("Instantaneous Page Loads:", " Low file footprints (< 100KB total code weight) and absence of external frameworks ensure sub-100ms render speeds."),
        ("Low Resource Consumption:", " The client handles BMR calculations and portion scaling locally, eliminating API server load."),
        ("Browser Offline Compatibility:", " Clean local code makes it a good candidate for offline service worker upgrades.")
    ]
    
    for title, desc in desc_l:
        p = tf12_l.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Right Column - Future Enhancements
    right_box = slide12.shapes.add_textbox(Inches(6.983), Inches(1.7), Inches(5.6), Inches(4.8))
    tf12_r = right_box.text_frame
    tf12_r.word_wrap = True
    tf12_r.margin_left = tf12_r.margin_right = tf12_r.margin_top = tf12_r.margin_bottom = 0
    
    h_r = tf12_r.paragraphs[0]
    h_r.text = "Future Roadmap Ideas"
    h_r.font.name = "Georgia"
    h_r.font.size = Pt(18)
    h_r.font.bold = True
    h_r.font.color.rgb = COLOR_PRIMARY
    h_r.space_after = Pt(14)
    
    desc_r = [
        ("Progressive Web App (PWA):", " Add service worker cache maps and manifest declarations to enable complete offline access directly from home screens."),
        ("Advanced Client Databases:", " Leverage `IndexedDB` to save multi-week plans and custom user meal logs locally."),
        ("PDF & CSV Exporters:", " Support direct CSV/JSON downloads of consolidated grocery lists and weekly schedules."),
        ("Offline AI Assistants:", " Integrate local WebLLM scripts to suggest personalized recipes matching user macros entirely in-browser.")
    ]
    
    for title, desc in desc_r:
        p = tf12_r.add_paragraph()
        p.space_after = Pt(10)
        run_title = p.add_run()
        run_title.text = "• " + title
        run_title.font.name = "Arial"
        run_title.font.size = Pt(13)
        run_title.font.bold = True
        run_title.font.color.rgb = COLOR_ACCENT
        
        run_desc = p.add_run()
        run_desc.text = desc
        run_desc.font.name = "Arial"
        run_desc.font.size = Pt(13)
        run_desc.font.color.rgb = COLOR_PRIMARY

    # Save presentation
    output_path = "d:\\New folder\\NutriPlan_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    create_deck()
