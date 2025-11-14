import streamlit as st
import random

# ============ PAGE CONFIG ============
st.set_page_config(
    page_title="ML & Data 60-Day Course",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============ CUSTOM CSS ============
st.markdown("""
<style>
    * { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    
    .day-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 40px;
        border-radius: 15px;
        margin-bottom: 30px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(0,0,0,0.3);
    }
    
    .day-header h1 {
        margin: 0;
        font-size: 2.5em;
    }
    
    .theory-box {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 25px;
        border-radius: 12px;
        border-left: 5px solid #667eea;
        margin: 15px 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        margin: 10px 0;
    }
    
    .stat-card h3 { margin: 0; font-size: 0.9em; opacity: 0.9; }
    .stat-card h2 { margin: 10px 0 0 0; font-size: 2em; }
    
    .success-box {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid #28a745;
        color: #333;
    }
    
    .error-box {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid #dc3545;
        color: #333;
    }
    
    .info-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    
    .flashcard {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 60px 40px;
        border-radius: 15px;
        text-align: center;
        min-height: 350px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        cursor: pointer;
        box-shadow: 0 8px 20px rgba(0,0,0,0.3);
        font-size: 22px;
        font-weight: 500;
    }
    
    .nav-btn {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 12px 24px;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .nav-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.3);
    }
    
    .answer-item {
        background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);
        padding: 15px;
        border-radius: 10px;
        margin: 8px 0;
        border: 2px solid #667eea;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .answer-item:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    
    .function-card {
        background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);
        padding: 20px;
        border-radius: 12px;
        border: 2px solid #667eea;
        margin: 10px 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# ============ SESSION STATE INITIALIZATION ============
if 'current_day' not in st.session_state:
    st.session_state.current_day = 1
if 'tf_current' not in st.session_state:
    st.session_state.tf_current = 0
if 'fb_current' not in st.session_state:
    st.session_state.fb_current = 0
if 'st_current' not in st.session_state:
    st.session_state.st_current = 0
if 'fc_current' not in st.session_state:
    st.session_state.fc_current = 0
if 'flipped' not in st.session_state:
    st.session_state.flipped = False
if 'tf_answers' not in st.session_state:
    st.session_state.tf_answers = {}

# ============ SIDEBAR ============
st.sidebar.title("📚 60-Day ML & Data Course")
day = st.sidebar.slider("Select Day:", 1, 60, 1)
st.session_state.current_day = day

st.sidebar.markdown("---")
st.sidebar.info(f"📅 **Day {day}** of 60\n\nProgress: {(day/60)*100:.1f}%")
st.sidebar.progress(day/60)

# ============ DAY 1 CONTENT ============
if st.session_state.current_day == 1:
    
    st.markdown("""
    <div class="day-header">
        <h1>📅 Day 1: Foundations of ML & Data Basics</h1>
        <p>Master the fundamentals of Machine Learning and Data Concepts</p>
    </div>
    """, unsafe_allow_html=True)
    
    # TABS
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "📖 Theory", 
        "🎯 Flashcards", 
        "📝 Fill Blanks", 
        "🔗 Match", 
        "✅ True/False",
        "📋 Reference",
        "🔧 Functions"
    ])
    
    # ==================== TAB 1: THEORY ====================
    with tab1:
        st.markdown("## 📖 Theory & Concepts")
        
        theory_topics = {
            "What is Machine Learning?": """
            **Machine Learning (ML)** is how we make computers learn from examples instead of rules.
            
            ### Traditional Programming vs Machine Learning
            
            **Traditional Programming:** You write rules → Computer applies them → Output
            
            **Machine Learning:** You provide data → Computer learns patterns → Output
            
            ### Real-World Examples:
            - 🎬 TikTok suggesting videos
            - 📧 Gmail spam filtering
            - 🎥 Netflix recommendations
            - 👤 Face recognition
            """,
            
            "ML Lifecycle": """
            ### The ML Lifecycle (10 Steps):
            
            1. **Problem Definition** - Understand the business problem
            2. **Data Collection** - Gather relevant data
            3. **Data Preparation** - Clean and prepare
            4. **Model Selection** - Choose algorithms
            5. **Model Training** - Fit the model
            6. **Model Evaluation** - Assess performance
            7. **Hyperparameter Tuning** - Optimize parameters
            8. **Deployment** - Put into production
            9. **Monitoring** - Track performance
            10. **Maintenance** - Update continuously
            
            **Key Principle:** Garbage In = Garbage Out ⚠️
            """,
            
            "Types of Data": """
            ### Three Main Data Types:
            
            **1. Structured Data** 📊
            - Well-organized with rows & columns
            - Examples: Databases, CSV files
            - Easy to analyze
            
            **2. Semi-Structured Data** 🔀
            - Has some structure, flexible format
            - Examples: JSON, XML, Logs
            - Requires parsing
            
            **3. Unstructured Data** 📸
            - No predefined structure
            - Examples: Emails, Tweets, Images, Videos
            - Most complex to process
            """,
            
            "Data Storage": """
            ### Data Lake vs Data Warehouse
            
            **Data Lake 🌊**
            - Stores raw data (all types)
            - Cost-effective
            - Pattern: ELT (Extract-Load-Transform)
            
            **Data Warehouse 🏢**
            - Stores processed data (structured only)
            - Optimized for queries
            - Pattern: ETL (Extract-Transform-Load)
            
            **Workflow:** Raw Data → Lake → Transform → Warehouse → Analytics
            """,
            
            "AWS SageMaker": """
            **Amazon SageMaker** - Main AWS ML Platform
            
            ### Key Components:
            - 📊 Data Wrangler - Prepare data
            - 🏪 Feature Store - Store features
            - 📓 Studio - Notebooks
            - 🎓 Training Jobs - Train models
            - 🚀 Endpoints - Deploy models
            - 👀 Model Monitor - Monitor production
            - 🤖 Autopilot - AutoML
            - 🎯 Clarify - Bias detection
            
            ✅ Covers 80%+ of ML exams!
            """,
            
            "Amazon S3": """
            **Amazon S3** - Simple Storage Service
            
            ### Key Facts:
            - 📦 Object Storage (not file/block)
            - ♾️ Infinitely scalable
            - 🔑 Objects stored by key name
            - 🪣 Buckets are containers
            - 📁 FLAT structure (no true folders)
            - 🌍 Names globally unique
            - 🔒 Private by default
            - ⚠️ **Max 5TB per object (HARD LIMIT)**
            """
        }
        
        topic = st.selectbox("📌 Select Topic:", list(theory_topics.keys()))
        st.markdown(f'<div class="theory-box">{theory_topics[topic]}</div>', unsafe_allow_html=True)
    
    # ==================== TAB 2: FLASHCARDS ====================
    with tab2:
        st.markdown("## 🎯 Interactive Flashcards")
        
        flashcards = [
            {"q": "What is Machine Learning?", "a": "ML teaches computers to learn from examples instead of hardcoded rules."},
            {"q": "Traditional vs ML?", "a": "Traditional: Write rules. ML: Provide data and computer learns rules."},
            {"q": "3 Vs of Big Data?", "a": "Volume (how much), Velocity (how fast), Variety (what types)."},
            {"q": "Structured Data?", "a": "Organized data with schema, rows & columns. Examples: Databases, CSVs."},
            {"q": "Unstructured Data?", "a": "Data with no structure. Examples: Emails, Tweets, Images, Videos."},
            {"q": "Semi-Structured Data?", "a": "Has some structure, flexible format. Examples: JSON, XML, Logs."},
            {"q": "Data Lake?", "a": "Stores raw data (all types), cost-effective, uses ELT pattern."},
            {"q": "Data Warehouse?", "a": "Stores processed structured data, optimized for queries, uses ETL."},
            {"q": "What is ETL?", "a": "Extract-Transform-Load: transform before storing to warehouse."},
            {"q": "What is ELT?", "a": "Extract-Load-Transform: store first to lake, transform later."},
        ]
        
        col1, col2, col3 = st.columns(3)
        col1.markdown(f'<div class="stat-card"><h3>📊 Total</h3><h2>{len(flashcards)}</h2></div>', unsafe_allow_html=True)
        col2.markdown(f'<div class="stat-card"><h3>📌 Current</h3><h2>{st.session_state.fc_current + 1}</h2></div>', unsafe_allow_html=True)
        pct = ((st.session_state.fc_current + 1) / len(flashcards) * 100)
        col3.markdown(f'<div class="stat-card"><h3>⏳ Progress</h3><h2>{pct:.0f}%</h2></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        card = flashcards[st.session_state.fc_current]
        
        col_left, col_center, col_right = st.columns([1, 2, 1])
        
        with col_center:
            if st.button("🔄 Flip Card", use_container_width=True):
                st.session_state.flipped = not st.session_state.flipped
                st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(f"""
            <div class="flashcard">
                <div style="font-size: 14px; opacity: 0.9; margin-bottom: 20px;">
                    {'✨ ANSWER' if st.session_state.flipped else '❓ QUESTION'}
                </div>
                {card['a'] if st.session_state.flipped else card['q']}
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("⬅️ Previous", use_container_width=True):
                if st.session_state.fc_current > 0:
                    st.session_state.fc_current -= 1
                    st.session_state.flipped = False
                    st.rerun()
        
        with col2:
            if st.button("🔀 Random", use_container_width=True):
                st.session_state.fc_current = random.randint(0, len(flashcards) - 1)
                st.session_state.flipped = False
                st.rerun()
        
        with col3:
            if st.button("Next ➡️", use_container_width=True):
                if st.session_state.fc_current < len(flashcards) - 1:
                    st.session_state.fc_current += 1
                    st.session_state.flipped = False
                    st.rerun()
    
    # ==================== TAB 3: FILL BLANKS ====================
    with tab3:
        st.markdown("## 📝 Fill in the Blanks")
        
        fill_blanks = [
            {"statement": "ML learns from _____ instead of rules.", "answer": "examples", "options": ["examples", "code", "instructions", "servers"], "explanation": "ML learns from data/examples, not hardcoded rules."},
            {"statement": "The 3 Vs are Volume, _____, and Variety.", "answer": "Velocity", "options": ["Velocity", "Validity", "Value", "Volatility"], "explanation": "Volume (amount), Velocity (speed), Variety (types)."},
            {"statement": "_____ data is well-organized with schema.", "answer": "Structured", "options": ["Structured", "Unstructured", "Semi-structured", "Raw"], "explanation": "Structured data has clear schema like databases."},
            {"statement": "Data Lake uses _____ pattern.", "answer": "ELT", "options": ["ETL", "ELT", "LET", "TEL"], "explanation": "Lakes use ELT: Extract-Load-Transform (store first)."},
            {"statement": "Data Warehouse uses _____ pattern.", "answer": "ETL", "options": ["ETL", "ELT", "LET", "TEL"], "explanation": "Warehouses use ETL: Extract-Transform-Load (transform first)."},
            {"statement": "Max S3 object size is _____ (HARD LIMIT).", "answer": "5TB", "options": ["1TB", "5TB", "10TB", "Unlimited"], "explanation": "5TB is absolute maximum per S3 object - critical!"},
        ]
        
        col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
        with col_nav1:
            if st.button("⬅️ Previous", key="fb_prev", use_container_width=True):
                if st.session_state.fb_current > 0:
                    st.session_state.fb_current -= 1
                    st.rerun()
        
        with col_nav2:
            st.markdown(f'<div class="stat-card"><h3>Question</h3><h2>{st.session_state.fb_current + 1}/{len(fill_blanks)}</h2></div>', unsafe_allow_html=True)
        
        with col_nav3:
            if st.button("Next ➡️", key="fb_next", use_container_width=True):
                if st.session_state.fb_current < len(fill_blanks) - 1:
                    st.session_state.fb_current += 1
                    st.rerun()
        
        st.markdown("---")
        
        item = fill_blanks[st.session_state.fb_current]
        st.markdown(f"### ❓ {item['statement']}")
        
        col_select, col_check = st.columns([3, 1])
        with col_select:
            selected = st.selectbox("Choose answer:", item["options"], key=f"fb_{st.session_state.fb_current}", label_visibility="collapsed")
        
        with col_check:
            if st.button("✓ Check", key=f"fb_check_{st.session_state.fb_current}"):
                if selected == item["answer"]:
                    st.markdown(f'<div class="success-box"><h4>✅ Correct!</h4></div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-box"><h4>❌ Wrong! Answer: {item["answer"]}</h4></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="info-box">{item["explanation"]}</div>', unsafe_allow_html=True)
    
    # ==================== TAB 4: MATCH ====================
    with tab4:
        st.markdown("## 🔗 Match the Following")
        
        match_sets = {
            "Data Types": [
                ("Structured", "Organized with schema & rows"),
                ("Unstructured", "No structure, requires parsing"),
                ("Semi-Structured", "Has structure, flexible"),
                ("Data Lake", "Raw data storage"),
                ("Data Warehouse", "Processed data storage"),
            ],
            "Concepts": [
                ("Extract", "Pull data from sources"),
                ("Transform", "Clean & prepare data"),
                ("Load", "Store in destination"),
                ("ETL", "Used by Warehouses"),
                ("ELT", "Used by Lakes"),
            ]
        }
        
        set_name = st.selectbox("Choose Set:", list(match_sets.keys()), key="match_set")
        pairs = match_sets[set_name]
        
        st.markdown(f"### {set_name}")
        st.info("👇 Definitions are shuffled. Match mentally!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📌 Terms")
            for i, (term, _) in enumerate(pairs, 1):
                st.markdown(f'<div class="answer-item"><strong>{i}. {term}</strong></div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown("#### ✓ Definitions")
            definitions = [defn for _, defn in pairs]
            random.shuffle(definitions)
            for i, defn in enumerate(definitions, 1):
                st.markdown(f'<div class="answer-item">{i}. {defn}</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        if st.checkbox("📝 Show Answers"):
            st.markdown("### ✅ Answer Key:")
            for i, (term, defn) in enumerate(pairs, 1):
                st.markdown(f'<div class="success-box"><strong>{i}. {term}</strong> → {defn}</div>', unsafe_allow_html=True)
    
    # ==================== TAB 5: TRUE/FALSE ====================
    with tab5:
        st.markdown("## ✅ True or False")
        
        tf_questions = [
            {"statement": "ML is same as Traditional Programming.", "answer": False, "explanation": "ML learns from data; traditional uses hardcoded rules."},
            {"statement": "S3 max object size is 5TB (HARD LIMIT).", "answer": True, "explanation": "Critical fact: 5TB is absolute maximum!"},
            {"statement": "S3 has true folder hierarchy.", "answer": False, "explanation": "S3 is FLAT; folders are just naming convention."},
            {"statement": "Data Lakes store only structured data.", "answer": False, "explanation": "Lakes store all types: structured, semi, unstructured."},
            {"statement": "Warehouses use ETL pattern.", "answer": True, "explanation": "Transform before loading to warehouse."},
        ]
        
        col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
        with col_nav1:
            if st.button("⬅️ Previous", key="tf_prev", use_container_width=True):
                if st.session_state.tf_current > 0:
                    st.session_state.tf_current -= 1
                    st.rerun()
        
        with col_nav2:
            st.markdown(f'<div class="stat-card"><h3>Question</h3><h2>{st.session_state.tf_current + 1}/{len(tf_questions)}</h2></div>', unsafe_allow_html=True)
        
        with col_nav3:
            if st.button("Next ➡️", key="tf_next", use_container_width=True):
                if st.session_state.tf_current < len(tf_questions) - 1:
                    st.session_state.tf_current += 1
                    st.rerun()
        
        st.markdown("---")
        
        item = tf_questions[st.session_state.tf_current]
        st.markdown(f"### ❓ {item['statement']}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("✅ TRUE", key=f"tf_true_{st.session_state.tf_current}", use_container_width=True):
                if item["answer"] == True:
                    st.markdown('<div class="success-box"><h4>✅ Correct!</h4></div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box"><h4>❌ Wrong! Answer: FALSE</h4></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="info-box">{item["explanation"]}</div>', unsafe_allow_html=True)
        
        with col2:
            if st.button("❌ FALSE", key=f"tf_false_{st.session_state.tf_current}", use_container_width=True):
                if item["answer"] == False:
                    st.markdown('<div class="success-box"><h4>✅ Correct!</h4></div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box"><h4>❌ Wrong! Answer: TRUE</h4></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="info-box">{item["explanation"]}</div>', unsafe_allow_html=True)
    
    # ==================== TAB 6: REFERENCE ====================
    with tab6:
        st.markdown("## 📋 Data Formats Reference")
        
        formats = {
            "CSV": {"readable": "✅ Yes", "use": "Small-medium datasets", "pros": ["Easy read", "Universal", "Simple edit"], "cons": ["Not scalable", "No schema", "No nesting"]},
            "JSON": {"readable": "✅ Yes", "use": "APIs & data exchange", "pros": ["Flexible", "Nested", "Human-readable"], "cons": ["Large size", "No compression", "Slow for big data"]},
            "Parquet": {"readable": "❌ Binary", "use": "Big data analytics", "pros": ["Compressed", "Fast queries", "Columnar"], "cons": ["Not readable", "Slow writes", "Complex"]},
            "Avro": {"readable": "❌ Binary", "use": "Real-time processing", "pros": ["Schema evolution", "Efficient", "Stores schema"], "cons": ["Binary", "Complex"]},
            "Protobuf": {"readable": "❌ Binary", "use": "SageMaker training", "pros": ["Efficient", "Schema evolution"], "cons": ["Binary", "Learning curve"]},
        }
        
        fmt_name = st.selectbox("Select Format:", list(formats.keys()), key="format_sel")
        fmt = formats[fmt_name]
        
        col1, col2 = st.columns(2)
        col1.markdown(f'<div class="stat-card"><h3>📖 Readable</h3><h2>{fmt["readable"]}</h2></div>', unsafe_allow_html=True)
        col2.markdown(f'<div class="stat-card"><h3>🎯 Use Case</h3><h2>{fmt["use"]}</h2></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### ✅ Pros")
            for pro in fmt["pros"]:
                st.markdown(f'<div class="answer-item">✓ {pro}</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown("### ❌ Cons")
            for con in fmt["cons"]:
                st.markdown(f'<div class="answer-item">✗ {con}</div>', unsafe_allow_html=True)
    
    # ==================== TAB 7: STREAMLIT FUNCTIONS ====================
    with tab7:
        st.markdown("## 🔧 Streamlit Functions - Learn & Practice")
        
        functions = [
            {"name": "st.title()", "syntax": 'st.title("My Title")', "desc": "Display large title", "use": "Main app heading", "output": "# My Title", "quiz": ("st.title() displays:", ["Large title", "Small text", "Button"], 0)},
            {"name": "st.header()", "syntax": 'st.header("Header")', "desc": "Display medium header", "use": "Section headers", "output": "## Header", "quiz": ("st.header() is:", ["Same as title", "Smaller than title", "Larger than title"], 1)},
            {"name": "st.subheader()", "syntax": 'st.subheader("Sub")', "desc": "Display small header", "use": "Subsections", "output": "### Sub", "quiz": ("st.subheader() displays:", ["Large header", "Small header", "Text"], 1)},
            {"name": "st.write()", "syntax": 'st.write("Hello")', "desc": "Write text/data", "use": "Display anything", "output": "Hello", "quiz": ("st.write() can show:", ["Only text", "Text & dataframes", "Only numbers"], 1)},
            {"name": "st.markdown()", "syntax": 'st.markdown("**Bold**")', "desc": "Formatted text", "use": "Bold, italics, HTML", "output": "Formatted text", "quiz": ("st.markdown() supports:", ["Plain text", "Markdown & HTML", "Only LaTeX"], 1)},
            {"name": "st.button()", "syntax": 'st.button("Click")', "desc": "Clickable button", "use": "User interactions", "output": "Returns True when clicked", "quiz": ("st.button() returns:", ["String", "Boolean", "Number"], 1)},
            {"name": "st.slider()", "syntax": 'st.slider("Age", 0, 100)', "desc": "Numeric slider", "use": "Select number range", "output": "Slider widget", "quiz": ("st.slider() is for:", ["Text input", "Number selection", "List selection"], 1)},
            {"name": "st.selectbox()", "syntax": 'st.selectbox("Choose", [A,B])', "desc": "Dropdown menu", "use": "Select from options", "output": "Dropdown widget", "quiz": ("st.selectbox() creates:", ["Multiple select", "Dropdown", "Buttons"], 1)},
            {"name": "st.columns()", "syntax": 'st.columns(2)', "desc": "Side-by-side layout", "use": "Organize horizontally", "output": "Two columns", "quiz": ("st.columns() is used for:", ["Buttons", "Layout", "Messages"], 1)},
            {"name": "st.tabs()", "syntax": 'st.tabs(["T1", "T2"])', "desc": "Tabbed interface", "use": "Organize content", "output": "Tabbed sections", "quiz": ("st.tabs() creates:", ["Buttons", "Tabs", "Columns"], 1)},
            {"name": "st.session_state", "syntax": 'st.session_state.x = 0', "desc": "Persistent variables", "use": "Remember state", "output": "Variable persists", "quiz": ("session_state is for:", ["Display", "Store variables", "Buttons"], 1)},
            {"name": "st.info()", "syntax": 'st.info("Info")', "desc": "Info message", "use": "Show information", "output": "Blue box", "quiz": ("st.info() shows:", ["Error", "Info", "Warning"], 1)},
            {"name": "st.success()", "syntax": 'st.success("Done")', "desc": "Success message", "use": "Confirm action", "output": "Green box", "quiz": ("st.success() displays:", ["Info", "Success", "Error"], 1)},
            {"name": "st.error()", "syntax": 'st.error("Error")', "desc": "Error message", "use": "Show errors", "output": "Red box", "quiz": ("st.error() shows:", ["Error", "Info", "Success"], 0)},
            {"name": "st.warning()", "syntax": 'st.warning("Warn")', "desc": "Warning message", "use": "Alert users", "output": "Orange box", "quiz": ("st.warning() displays:", ["Error", "Warning", "Info"], 1)},
        ]
        
        col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
        with col_nav1:
            if st.button("⬅️ Previous", key="st_prev", use_container_width=True):
                if st.session_state.st_current > 0:
                    st.session_state.st_current -= 1
                    st.rerun()
        
        with col_nav2:
            st.markdown(f'<div class="stat-card"><h3>Function</h3><h2>{st.session_state.st_current + 1}/{len(functions)}</h2></div>', unsafe_allow_html=True)
        
        with col_nav3:
            if st.button("Next ➡️", key="st_next", use_container_width=True):
                if st.session_state.st_current < len(functions) - 1:
                    st.session_state.st_current += 1
                    st.rerun()
        
        st.markdown("---")
        
        func = functions[st.session_state.st_current]
        
        col1, col2 = st.columns(2)
        col1.markdown(f'<div class="stat-card"><h3>Function</h3><h2>{func["name"]}</h2></div>', unsafe_allow_html=True)
        col2.markdown(f'<div class="info-box"><strong>Syntax:</strong><br><code>{func["syntax"]}</code></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown(f'<div class="theory-box"><h4>📖 Description</h4><p>{func["desc"]}</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="theory-box"><h4>🎯 Use Case</h4><p>{func["use"]}</p></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="success-box"><h4>✅ Output</h4><p>{func["output"]}</p></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### ❓ Quick Quiz")
        
        quiz_q, quiz_opts, quiz_ans = func["quiz"]
        st.markdown(f"**Q: {quiz_q}**")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button(f"A) {quiz_opts[0]}", key=f"st_q0_{st.session_state.st_current}", use_container_width=True):
                if 0 == quiz_ans:
                    st.markdown('<div class="success-box"><h4>✅ Correct!</h4></div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-box"><h4>❌ Wrong! Answer: {quiz_opts[quiz_ans]}</h4></div>', unsafe_allow_html=True)
        
        with col2:
            if st.button(f"B) {quiz_opts[1]}", key=f"st_q1_{st.session_state.st_current}", use_container_width=True):
                if 1 == quiz_ans:
                    st.markdown('<div class="success-box"><h4>✅ Correct!</h4></div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-box"><h4>❌ Wrong! Answer: {quiz_opts[quiz_ans]}</h4></div>', unsafe_allow_html=True)
        
        with col3:
            if st.button(f"C) {quiz_opts[2]}", key=f"st_q2_{st.session_state.st_current}", use_container_width=True):
                if 2 == quiz_ans:
                    st.markdown('<div class="success-box"><h4>✅ Correct!</h4></div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-box"><h4>❌ Wrong! Answer: {quiz_opts[quiz_ans]}</h4></div>', unsafe_allow_html=True)

# ============ OTHER DAYS ====================
else:
    st.markdown(f"""
    <div class="day-header">
        <h1>📅 Day {st.session_state.current_day}</h1>
        <p>Coming Soon! 🚀</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.info(f"""
    ### 📚 Content for Day {st.session_state.current_day} is under development!
    
    **Available:** Day 1 - Complete ✅
    
    **Coming:** Days 2-60 with specialized content
    """)
    
    col1, col2, col3 = st.columns(3)
    col1.markdown(f'<div class="stat-card"><h3>📅 Current Day</h3><h2>{st.session_state.current_day}</h2></div>', unsafe_allow_html=True)
    col2.markdown(f'<div class="stat-card"><h3>📊 Progress</h3><h2>{(st.session_state.current_day/60)*100:.1f}%</h2></div>', unsafe_allow_html=True)
    col3.markdown(f'<div class="stat-card"><h3>📖 Days Left</h3><h2>{60 - st.session_state.current_day}</h2></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📚 Need a refresher? Go back to Day 1!")
    st.markdown("""
    <div class="theory-box">
        <h4>Day 1 Topics:</h4>
        <ul>
            <li>🧠 What is Machine Learning?</li>
            <li>🔄 ML Lifecycle</li>
            <li>📊 Types of Data</li>
            <li>🗄️ Data Storage (Lakes vs Warehouses)</li>
            <li>☁️ AWS SageMaker Overview</li>
            <li>📦 Amazon S3 Basics</li>
            <li>🔧 Streamlit Functions</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)