import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="CareerPath AI | Smart Career Guidance",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- CAREER DATABASE --------------------
# Salary ranges are indicative monthly estimates, not guaranteed offers.
CAREERS = {
    "Biology": [
        {"name":"Doctor (MBBS)", "india":"₹50,000–₹1,50,000", "abroad":"₹3,00,000–₹10,00,000+",
         "why":"A strong choice if you enjoy human biology, diagnosis and helping people.",
         "importance":"Doctors diagnose, treat and prevent illnesses and support public health.",
         "pros":["Meaningful work and social impact","Many specialisations","Opportunities in India and abroad"],
         "cons":["Long and demanding education","High responsibility and pressure","Competitive entrance examinations"],
         "education":"MBBS, internship and relevant postgraduate training for specialisation.",
         "skills":"Biology, communication, decision-making, empathy and continuous learning."},
        {"name":"Biotechnologist", "india":"₹25,000–₹80,000", "abroad":"₹2,00,000–₹6,00,000",
         "why":"Suitable if you like genetics, laboratory research and applying biology to technology.",
         "importance":"Biotechnology contributes to medicines, vaccines, agriculture and scientific research.",
         "pros":["Research and innovation opportunities","Work across healthcare and agriculture","Higher-study opportunities"],
         "cons":["Some roles require postgraduate study","Research jobs can be competitive","Lab work may be repetitive"],
         "education":"BSc Biotechnology, followed by MSc or specialised training where needed.",
         "skills":"Laboratory methods, genetics, data analysis and scientific writing."},
        {"name":"Pharmacist", "india":"₹20,000–₹55,000", "abroad":"₹2,00,000–₹5,00,000",
         "why":"A good option if you are interested in medicines, their effects and patient guidance.",
         "importance":"Pharmacists help ensure medicines are used safely and correctly.",
         "pros":["Healthcare career options","Roles in hospitals and industry","Potential to work in research or regulation"],
         "cons":["Licensing rules vary by country","Retail roles can involve shifts","Accuracy is essential"],
         "education":"DPharm or BPharm; registration and additional requirements depend on the role and country.",
         "skills":"Pharmacology, accuracy, communication and medicine safety."},
        {"name":"Microbiologist", "india":"₹22,000–₹65,000", "abroad":"₹1,80,000–₹5,00,000",
         "why":"Choose this if microorganisms, disease prevention and laboratory investigation interest you.",
         "importance":"Microbiologists support infection control, food safety, diagnostics and research.",
         "pros":["Work in healthcare and industry","Research opportunities","Specialised technical knowledge"],
         "cons":["Many research posts prefer postgraduate degrees","Laboratory safety is important","Entry-level pay varies"],
         "education":"BSc Microbiology; MSc can improve access to specialised roles.",
         "skills":"Aseptic technique, microscopy, analysis and documentation."},
        {"name":"Nutritionist / Dietitian", "india":"₹20,000–₹60,000", "abroad":"₹1,80,000–₹4,50,000",
         "why":"Suitable if you are interested in nutrition, food science and supporting healthier communities.",
         "importance":"Nutrition professionals help people make informed food choices and manage dietary needs.",
         "pros":["Hospitals, clinics and community roles","Education and wellness opportunities","Potential for specialisation"],
         "cons":["Credentials and licensing vary","Building experience takes time","Client outcomes can be gradual"],
         "education":"Degree in nutrition/dietetics; check local registration requirements.",
         "skills":"Nutrition science, communication, assessment and ethical practice."}
    ],
    "Physics": [
        {"name":"Physicist / Researcher","india":"₹35,000–₹1,00,000","abroad":"₹2,50,000–₹7,00,000",
         "why":"For students who enjoy understanding how the universe and matter work.",
         "importance":"Physics drives discoveries in energy, materials, space and technology.",
         "pros":["Intellectually challenging work","Research and teaching paths","Applications in many industries"],
         "cons":["Often needs MSc/PhD","Research positions are competitive","Long-term study may be required"],
         "education":"BSc Physics, MSc and PhD for many research roles.",
         "skills":"Mathematics, programming, experimentation and analytical thinking."},
        {"name":"Aerospace Engineer","india":"₹35,000–₹1,00,000","abroad":"₹3,00,000–₹8,00,000",
         "why":"A fit if you like mechanics, flight, space systems and engineering design.",
         "importance":"Aerospace engineers develop aircraft, spacecraft and related systems.",
         "pros":["Advanced technology sector","Design and testing work","International industry opportunities"],
         "cons":["Specialised and competitive field","Strong maths background needed","Some roles have strict eligibility requirements"],
         "education":"BTech/BE in Aerospace, Aeronautical or related engineering.",
         "skills":"Mechanics, mathematics, CAD, simulation and teamwork."},
        {"name":"Medical Physicist","india":"₹40,000–₹1,20,000","abroad":"₹3,00,000–₹8,00,000",
         "why":"Combines physics with healthcare and medical technology.",
         "importance":"Medical physicists support safe and accurate use of radiation and imaging technologies.",
         "pros":["Healthcare impact","Specialised professional pathway","Technology-focused work"],
         "cons":["Requires specialised postgraduate education","Training and certification rules vary","High attention to safety required"],
         "education":"Physics degree followed by an accredited medical physics postgraduate pathway.",
         "skills":"Radiation physics, imaging, mathematics and safety procedures."}
    ],
    "Chemistry": [
        {"name":"Chemical Engineer","india":"₹30,000–₹90,000","abroad":"₹2,50,000–₹7,00,000",
         "why":"For students interested in chemistry, industrial processes and problem-solving.",
         "importance":"Chemical engineers help produce medicines, fuels, materials and everyday products safely and efficiently.",
         "pros":["Wide industrial applications","Process and design roles","Opportunities across sectors"],
         "cons":["Some jobs involve industrial locations","Safety responsibility is high","Engineering mathematics is essential"],
         "education":"BTech/BE Chemical Engineering.",
         "skills":"Chemistry, mathematics, process design and safety."},
        {"name":"Pharmaceutical Scientist","india":"₹30,000–₹85,000","abroad":"₹2,50,000–₹7,00,000",
         "why":"A good choice if medicines and drug development interest you.",
         "importance":"Pharmaceutical scientists contribute to developing, testing and improving medicines.",
         "pros":["Healthcare research impact","Roles in pharma companies","Specialisation options"],
         "cons":["Advanced study may be preferred","Research can take years","Regulatory standards are demanding"],
         "education":"BPharm/BSc Chemistry or related degree; MSc/PhD for research roles.",
         "skills":"Analytical chemistry, lab practice, documentation and quality control."},
        {"name":"Analytical Chemist","india":"₹22,000–₹65,000","abroad":"₹1,80,000–₹5,00,000",
         "why":"Suitable if you enjoy experiments, instruments and identifying substances.",
         "importance":"Analytical chemists test the composition and quality of materials, medicines, water and food.",
         "pros":["Work in many industries","Practical laboratory role","Quality and research pathways"],
         "cons":["Repetitive testing in some roles","Instrument expertise takes practice","Entry pay varies by sector"],
         "education":"BSc Chemistry; MSc is useful for advanced roles.",
         "skills":"Instrumental analysis, precision, lab safety and data interpretation."}
    ],
    "Mathematics": [
        {"name":"Data Scientist","india":"₹40,000–₹1,20,000","abroad":"₹3,00,000–₹9,00,000",
         "why":"For students who enjoy mathematics, patterns, statistics and technology.",
         "importance":"Data scientists turn data into insights that support decisions and innovation.",
         "pros":["Demand across sectors","Mix of maths and computing","Many problem-solving opportunities"],
         "cons":["Requires continuous upskilling","Strong programming skills needed","Competition for entry-level roles"],
         "education":"BSc/ BTech in Mathematics, Statistics, Computer Science or related field.",
         "skills":"Statistics, Python, SQL, machine learning and communication."},
        {"name":"Actuary","india":"₹40,000–₹1,50,000","abroad":"₹3,00,000–₹10,00,000",
         "why":"A strong option if you like probability, statistics and financial problem-solving.",
         "importance":"Actuaries assess financial risk for insurance, pensions and businesses.",
         "pros":["Specialised professional career","Strong use of mathematics","Potential for career progression"],
         "cons":["Professional exams are demanding","Qualification takes sustained effort","Work can be detail-intensive"],
         "education":"Any suitable degree plus professional actuarial examinations.",
         "skills":"Probability, statistics, finance and analytical reasoning."},
        {"name":"Statistician","india":"₹30,000–₹90,000","abroad":"₹2,50,000–₹7,00,000",
         "why":"Choose this if you enjoy interpreting information and drawing evidence-based conclusions.",
         "importance":"Statistics supports research, public policy, healthcare and business decisions.",
         "pros":["Broad range of sectors","Research and analytics work","Useful transferable skills"],
         "cons":["Advanced roles may require postgraduate study","Data quality can be challenging","Some roles involve extensive reporting"],
         "education":"BSc Statistics/Mathematics; MSc can support specialisation.",
         "skills":"Statistics, probability, R/Python and data visualisation."}
    ],
    "Artificial Intelligence": [
        {"name":"Machine Learning Engineer","india":"₹50,000–₹1,50,000","abroad":"₹4,00,000–₹12,00,000",
         "why":"For students interested in building systems that learn from data.",
         "importance":"Machine learning supports recommendations, automation, forecasting and intelligent products.",
         "pros":["Innovative field","Cross-industry applications","Strong technical growth potential"],
         "cons":["Fast-changing skills","Requires coding and mathematics","Entry-level roles can be competitive"],
         "education":"BTech/BSc in CS, AI, Mathematics or related field; projects are important.",
         "skills":"Python, algorithms, statistics, ML frameworks and problem-solving."},
        {"name":"AI Engineer","india":"₹45,000–₹1,40,000","abroad":"₹3,50,000–₹10,00,000",
         "why":"Suitable if you want to build practical AI-powered applications.",
         "importance":"AI engineers develop systems that automate tasks and assist people and organisations.",
         "pros":["Wide range of applications","Creative technical work","Strong demand in some specialisations"],
         "cons":["Requires ongoing learning","Ethical and reliability issues","Strong software foundations needed"],
         "education":"Computer Science/AI degree or equivalent skills and portfolio.",
         "skills":"Python, APIs, data handling, model evaluation and software development."},
        {"name":"Data Analyst","india":"₹25,000–₹70,000","abroad":"₹2,00,000–₹5,50,000",
         "why":"A practical route for students who like data, charts and finding patterns.",
         "importance":"Data analysts help organisations understand performance and make informed decisions.",
         "pros":["Entry paths across industries","Useful business skills","Can progress into data science"],
         "cons":["Data cleaning can be repetitive","Deadlines may be tight","Tools and methods keep evolving"],
         "education":"Degree in any quantitative or relevant field plus a strong portfolio.",
         "skills":"Excel, SQL, Python, statistics and visualisation."}
    ],
    "Physical Education": [
        {"name":"Sports Coach","india":"₹20,000–₹70,000","abroad":"₹1,80,000–₹5,00,000",
         "why":"For students who enjoy sport, teaching and helping others develop skills.",
         "importance":"Coaches develop athletic skills, teamwork, discipline and safe training habits.",
         "pros":["Active work environment","Meaningful mentorship","Opportunities in schools and academies"],
         "cons":["Income can vary by employer","Evening/weekend schedules are common","Experience and credentials matter"],
         "education":"Relevant sports/physical education qualification and coaching certifications.",
         "skills":"Sport-specific knowledge, communication, planning and leadership."},
        {"name":"Sports Physiotherapist","india":"₹25,000–₹80,000","abroad":"₹2,00,000–₹6,00,000",
         "why":"Combines interest in human movement, rehabilitation and sports.",
         "importance":"Sports physiotherapists help people recover function and return safely to activity.",
         "pros":["Healthcare and sports settings","Direct client impact","Specialisation opportunities"],
         "cons":["Requires professional qualification","Work can be physically demanding","Registration rules vary"],
         "education":"Bachelor of Physiotherapy and required registration; specialisation may help.",
         "skills":"Anatomy, assessment, communication and rehabilitation planning."}
    ],
    "Fine Arts": [
        {"name":"Graphic Designer","india":"₹20,000–₹65,000","abroad":"₹1,80,000–₹5,00,000",
         "why":"For creative students who enjoy visual communication and digital design.",
         "importance":"Graphic designers communicate ideas through visual identities, layouts and media.",
         "pros":["Freelance and employment options","Portfolio shows ability","Work across many industries"],
         "cons":["Client feedback can be frequent","Deadlines can be demanding","Portfolio and software skills matter"],
         "education":"Fine Arts/design degree or strong practical portfolio.",
         "skills":"Composition, typography, colour theory and design software."},
        {"name":"Illustrator","india":"₹18,000–₹60,000","abroad":"₹1,50,000–₹4,50,000",
         "why":"A fit if you enjoy drawing, storytelling and creating original visuals.",
         "importance":"Illustrators create visuals for books, education, games, advertising and media.",
         "pros":["Creative expression","Multiple industries","Freelance opportunities"],
         "cons":["Income may fluctuate","Building a client base takes time","Revision cycles can be long"],
         "education":"Fine Arts/illustration training and a focused portfolio.",
         "skills":"Drawing, visual storytelling, digital illustration and time management."}
    ],
    "English": [
        {"name":"Content Writer / Editor","india":"₹20,000–₹65,000","abroad":"₹1,80,000–₹5,00,000",
         "why":"For students who enjoy language, research and explaining ideas clearly.",
         "importance":"Writers and editors make information accessible across education, media and business.",
         "pros":["Many industries need communication","Remote/freelance possibilities","Specialisation options"],
         "cons":["Deadlines can be tight","Entry pay varies","Strong research and editing are essential"],
         "education":"Any relevant degree; writing samples and experience are valuable.",
         "skills":"Grammar, research, editing, storytelling and digital communication."},
        {"name":"Teacher / English Educator","india":"₹25,000–₹75,000","abroad":"₹2,00,000–₹5,50,000",
         "why":"Suitable if you enjoy literature, communication and helping others learn.",
         "importance":"English educators develop communication, reading and critical-thinking skills.",
         "pros":["Meaningful educational impact","School and tutoring pathways","Professional development options"],
         "cons":["Preparation and assessment take time","Qualifications vary by institution","Classroom management is important"],
         "education":"Relevant degree plus BEd/teaching qualification where required.",
         "skills":"Language proficiency, lesson planning, communication and patience."}
    ],
    "Hindi": [
        {"name":"Hindi Teacher / Lecturer","india":"₹25,000–₹75,000","abroad":"₹1,80,000–₹4,50,000",
         "why":"For students interested in language, literature and education.",
         "importance":"Hindi educators preserve literary knowledge and strengthen language skills.",
         "pros":["Education-sector opportunities","Cultural and academic contribution","Tutoring and content options"],
         "cons":["Institutional qualifications required","Opportunities vary by location","Further study may be needed"],
         "education":"BA Hindi, MA Hindi and teaching qualifications as required.",
         "skills":"Literature, grammar, communication and teaching."},
        {"name":"Translator / Interpreter","india":"₹20,000–₹70,000","abroad":"₹2,00,000–₹6,00,000",
         "why":"A good fit if you are fluent in Hindi and another language.",
         "importance":"Translators make information and communication accessible across languages.",
         "pros":["Work in media, publishing and organisations","Specialised language work","Freelance possibilities"],
         "cons":["Accuracy and context are critical","Work availability can fluctuate","Specialisation takes practice"],
         "education":"Language degree/certification and strong bilingual proficiency.",
         "skills":"Writing, listening, cultural awareness and subject knowledge."}
    ]
}

SUBJECT_ALIASES = {
    "bio":"Biology", "biology":"Biology", "medical":"Biology",
    "phy":"Physics", "physics":"Physics",
    "chem":"Chemistry", "chemistry":"Chemistry",
    "math":"Mathematics", "maths":"Mathematics", "mathematics":"Mathematics",
    "ai":"Artificial Intelligence", "artificial intelligence":"Artificial Intelligence",
    "pe":"Physical Education", "physical":"Physical Education", "physical education":"Physical Education",
    "art":"Fine Arts", "fine arts":"Fine Arts",
    "english":"English", "hindi":"Hindi"
}

def normalise_subject(value):
    key = value.strip().lower()
    return SUBJECT_ALIASES.get(key, value.strip().title())

def all_careers():
    return [(subject, career) for subject, careers in CAREERS.items() for career in careers]

def smart_match(subject, interest, work_style, priority):
    """Transparent rule-based recommendation engine; no external API required."""
    records = CAREERS.get(subject, [])
    scored = []
    for career in records:
        score = 0
        text = (career["name"] + " " + career["why"] + " " + career["skills"] + " " + career["importance"]).lower()
        if interest == "Helping people" and any(x in text for x in ["health", "patient", "people", "coach", "teacher", "rehabilitation"]):
            score += 3
        if interest == "Technology & innovation" and any(x in text for x in ["technology", "data", "engineer", "research", "programming", "ai"]):
            score += 3
        if interest == "Creativity & communication" and any(x in text for x in ["creative", "visual", "writing", "language", "communication", "design"]):
            score += 3
        if interest == "Research & discovery" and any(x in text for x in ["research", "scientific", "analysis", "laboratory", "statistics"]):
            score += 3
        if work_style == "Working with people" and any(x in text for x in ["people", "patient", "communication", "teaching", "client"]):
            score += 2
        if work_style == "Working with technology/data" and any(x in text for x in ["data", "technology", "instrument", "programming", "analysis"]):
            score += 2
        if work_style == "Creative / independent work" and any(x in text for x in ["creative", "design", "writing", "illustration"]):
            score += 2
        if priority == "Stable professional pathway" and any(x in text for x in ["doctor", "pharmacist", "teacher", "physiotherapist", "actuary"]):
            score += 2
        if priority == "Innovation and growth" and any(x in text for x in ["engineer", "scientist", "research", "data", "ai"]):
            score += 2
        scored.append((score, career))
    return sorted(scored, key=lambda x: x[0], reverse=True)

# -------------------- SIDEBAR --------------------
st.sidebar.title("🎓 CareerPath AI")
st.sidebar.caption("Smart career exploration for students")
page = st.sidebar.radio("Navigate", ["Home", "Explore Careers", "AI Career Assistant", "Compare Careers", "About Project"])
st.sidebar.divider()
st.sidebar.caption("Class 12 Capstone Project")
st.sidebar.caption("Built with Python + Streamlit")

# -------------------- HOME --------------------
if page == "Home":
    st.title("🎓 CareerPath AI")
    st.subheader("Discover a career that matches your subject and interests.")
    st.write("Explore career pathways, understand their importance, compare estimated salaries and make more informed academic decisions.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Subject areas", len(CAREERS))
    c2.metric("Career profiles", sum(len(v) for v in CAREERS.values()))
    c3.metric("Countries covered", "India + Abroad")
    st.divider()
    st.markdown("### 🔎 Start exploring")
    subject_input = st.selectbox("Choose your subject", list(CAREERS.keys()))
    if st.button("Explore careers", type="primary", use_container_width=True):
        st.session_state["selected_subject"] = subject_input
        st.session_state["page_from_home"] = True
        st.success("Subject selected. Open **Explore Careers** from the sidebar.")
    st.markdown("### What you can do here")
    a, b = st.columns(2)
    with a:
        st.markdown("**📚 Career information**")
        st.write("Learn about job roles, education pathways, importance, advantages and disadvantages.")
        st.markdown("**💰 Salary overview**")
        st.write("Compare indicative monthly salary ranges in India and abroad.")
    with b:
        st.markdown("**🤖 Smart recommendations**")
        st.write("Answer a few questions to receive career matches based on your interests.")
        st.markdown("**⚖️ Career comparison**")
        st.write("Compare two careers side by side before making a decision.")
    st.info("Salary ranges are broad illustrative estimates. Actual pay depends on qualifications, experience, employer, city and country.")

# -------------------- EXPLORE --------------------
elif page == "Explore Careers":
    st.title("📚 Explore Careers")
    typed = st.text_input("Enter a subject name (for example: Biology, Physics, AI)", value=st.session_state.get("selected_subject", ""))
    subject = normalise_subject(typed) if typed else ""
    if subject not in CAREERS:
        st.warning("Please enter or select one of the supported subjects below.")
        st.write("**Available subjects:** " + ", ".join(CAREERS.keys()))
        subject = st.selectbox("Or select a subject", list(CAREERS.keys()))
    careers = CAREERS[subject]
    st.markdown(f"### Career options related to **{subject}**")
    for i, career in enumerate(careers, 1):
        with st.expander(f"{i}. {career['name']}", expanded=(i == 1)):
            left, right = st.columns(2)
            with left:
                st.markdown("**💰 Estimated monthly salary**")
                st.write(f"India: **{career['india']}**")
                st.write(f"Abroad: **{career['abroad']}**")
                st.markdown("**🎯 Why choose this career?**")
                st.write(career["why"])
                st.markdown("**🌍 Importance**")
                st.write(career["importance"])
            with right:
                st.markdown("**🎓 Education pathway**")
                st.write(career["education"])
                st.markdown("**🧠 Important skills**")
                st.write(career["skills"])
            p, n = st.columns(2)
            with p:
                st.markdown("**✅ Advantages**")
                for item in career["pros"]:
                    st.write("• " + item)
            with n:
                st.markdown("**⚠️ Disadvantages / challenges**")
                for item in career["cons"]:
                    st.write("• " + item)
    st.caption("Salary figures are approximate monthly ranges in INR. Abroad figures are converted/expressed as broad INR-equivalent estimates and are not country-specific guarantees.")

# -------------------- AI ASSISTANT --------------------
elif page == "AI Career Assistant":
    st.title("🤖 AI Career Assistant")
    st.write("Answer these questions. The smart matching engine will rank careers from your selected subject.")
    subject = st.selectbox("1. Which subject do you want to build a career from?", list(CAREERS.keys()))
    interest = st.radio("2. What interests you most?", ["Helping people", "Technology & innovation", "Creativity & communication", "Research & discovery"])
    work_style = st.radio("3. Which work style sounds best?", ["Working with people", "Working with technology/data", "Creative / independent work"])
    priority = st.radio("4. What matters most in a career?", ["Stable professional pathway", "Innovation and growth", "Meaningful contribution"])
    if st.button("✨ Generate my career matches", type="primary", use_container_width=True):
        results = smart_match(subject, interest, work_style, priority)
        st.session_state["matches"] = [(score, career) for score, career in results]
        st.session_state["match_subject"] = subject
    if "matches" in st.session_state:
        st.markdown(f"### Your recommended career options in {st.session_state['match_subject']}")
        for rank, (score, career) in enumerate(st.session_state["matches"], 1):
            with st.container(border=True):
                st.markdown(f"**{rank}. {career['name']}**")
                st.write(f"India: {career['india']} per month  |  Abroad: {career['abroad']} per month")
                st.write(career["why"])
                st.caption(f"Match score: {score} — based on the answers you selected.")
        st.info("How the smart assistant works: it compares your interests and preferred work style with career descriptions and skills. It is a transparent rule-based recommendation system, not a human counsellor or a generative AI model.")
    st.caption("Use these suggestions as a starting point. Research course eligibility, entrance examinations and professional requirements before deciding.")

# -------------------- COMPARE --------------------
elif page == "Compare Careers":
    st.title("⚖️ Compare Careers")
    all_names = [f"{s} — {c['name']}" for s, c in all_careers()]
    first = st.selectbox("Select first career", all_names, index=0)
    second = st.selectbox("Select second career", all_names, index=min(1, len(all_names)-1))
    lookup = {f"{s} — {c['name']}": (s, c) for s, c in all_careers()}
    if first == second:
        st.warning("Choose two different careers to compare.")
    else:
        s1, c1 = lookup[first]
        s2, c2 = lookup[second]
        rows = [
            ("Subject", s1, s2),
            ("Monthly salary in India", c1["india"], c2["india"]),
            ("Monthly salary abroad", c1["abroad"], c2["abroad"]),
            ("Why choose it", c1["why"], c2["why"]),
            ("Importance", c1["importance"], c2["importance"]),
            ("Education", c1["education"], c2["education"]),
            ("Skills", c1["skills"], c2["skills"]),
            ("Advantages", "\n".join("• "+x for x in c1["pros"]), "\n".join("• "+x for x in c2["pros"])),
            ("Challenges", "\n".join("• "+x for x in c1["cons"]), "\n".join("• "+x for x in c2["cons"]))
        ]
        df = pd.DataFrame(rows, columns=["Comparison", c1["name"], c2["name"]])
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption("The comparison is informational. Salary estimates are broad ranges and may differ substantially by location and experience.")

# -------------------- ABOUT --------------------
elif page == "About Project":
    st.title("ℹ️ About CareerPath AI")
    st.markdown("""
    **CareerPath AI** is a student-focused career exploration website developed as a Class 12 Python capstone project.

    **Problem statement:** Students may find it difficult to connect school subjects with possible careers and understand the education, skills and opportunities associated with each option.

    **Proposed solution:** The website organises career information by subject, presents indicative salary ranges, explains career importance and challenges, and provides a smart recommendation feature.

    **Technology used**
    - Python
    - Streamlit for the web interface
    - Pandas for career comparison tables
    - Rule-based recommendation logic for automated career matching

    **Limitations and responsible use**
    - Salary ranges are estimates and should be independently verified.
    - Abroad salary figures are broad INR-equivalent estimates, not a promise of earnings.
    - The recommendation engine is a basic decision-support feature, not a validated psychometric test.
    - Course eligibility, entrance tests, licensing and visa requirements vary by institution and country.
    """)
    st.markdown("**Project objective:** Help students explore possibilities and make better-informed questions about their future.")

st.sidebar.divider()
st.sidebar.caption("© " + str(datetime.now().year) + " CareerPath AI")
