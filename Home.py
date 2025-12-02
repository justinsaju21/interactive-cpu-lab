import streamlit as st

st.set_page_config(
    page_title="Unit 4: Control & Pipelining",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    .module-card {
        background: #262730;
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin-bottom: 15px;
        transition: transform 0.2s;
    }
    .module-card:hover {
        transform: translateX(5px);
        border-left-color: #764ba2;
    }
    .feature-badge {
        display: inline-block;
        background: #667eea;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-size: 12px;
        margin: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🎓 Unit 4: Control Unit & Pipelining Lab</h1>
    <p style="font-size: 18px; margin-top: 10px;">An Interactive Platform for Computer Architecture Education</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
### 👋 Welcome to the Virtual Architecture Lab

This application is designed to help **ECE students** master the complex concepts of **CPU Design** through **interactive visualization**.
Instead of static diagrams, you'll see **real-time animated schematics** that bring theoretical concepts to life.

---
""")

# Lab Modules
st.markdown("### 📚 Lab Modules")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="module-card">
        <h3>🚌 1. Bus Organization</h3>
        <p><strong>Learn:</strong> Single vs Multi-Bus architectures</p>
        <p><strong>Visualize:</strong> Data path collisions and parallelism</p>
        <p><strong>Features:</strong></p>
        <span class="feature-badge">Side-by-side comparison</span>
        <span class="feature-badge">Cost analysis</span>
        <span class="feature-badge">Interactive quiz</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="module-card">
        <h3>⚡ 3. Pipeline Hazards</h3>
        <p><strong>Learn:</strong> 5-stage instruction pipeline (IF, ID, EX, MEM, WB)</p>
        <p><strong>Simulate:</strong> Data/Control hazards with stalls and flushes</p>
        <p><strong>Features:</strong></p>
        <span class="feature-badge">Animated execution</span>
        <span class="feature-badge">Step-by-step control</span>
        <span class="feature-badge">Performance metrics</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="module-card">
        <h3>📍 5. Addressing Modes</h3>
        <p><strong>Learn:</strong> EA calculation for different modes</p>
        <p><strong>Explore:</strong> Immediate, Direct, Indirect, Relative, Indexed</p>
        <p><strong>Features:</strong></p>
        <span class="feature-badge">Path visualization</span>
        <span class="feature-badge">Code examples</span>
        <span class="feature-badge">Performance comparison</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="module-card">
        <h3>🧠 2. Control Unit Design</h3>
        <p><strong>Compare:</strong> Hardwired vs Micro-programmed control</p>
        <p><strong>Visualize:</strong> Signal generation for instructions</p>
        <p><strong>Features:</strong></p>
        <span class="feature-badge">Interactive selection</span>
        <span class="feature-badge">Timing diagrams</span>
        <span class="feature-badge">Design trade-offs</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="module-card">
        <h3>📝 4. Instruction Formats</h3>
        <p><strong>Compare:</strong> 0, 1, 2, and 3-Address architectures</p>
        <p><strong>Understand:</strong> Stack, Accumulator, Register models</p>
        <p><strong>Features:</strong></p>
        <span class="feature-badge">Code density analysis</span>
        <span class="feature-badge">Expression evaluation</span>
        <span class="feature-badge">Real CPU examples</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Quick Start Guide
st.markdown("### 🚀 Quick Start Guide")

col_a, col_b, col_c = st.columns(3)

with col_a:
    st.markdown("""
    #### 1️⃣ Choose a Module
    Use the **sidebar** to navigate to any lab module. Start with **Bus Organization** for fundamentals.
    """)

with col_b:
    st.markdown("""
    #### 2️⃣ Interact
    Each module has **controls** in the sidebar. Experiment with different settings to see how the visualization changes.
    """)

with col_c:
    st.markdown("""
    #### 3️⃣ Test Yourself
    Complete the **quiz** in each module to reinforce your understanding. Immediate feedback helps you learn faster!
    """)

st.markdown("---")

# Learning Objectives
st.markdown("### 🎯 Learning Objectives")

objectives = """
By completing these labs, you will be able to:

1.  **Analyze** the performance impact of different bus architectures on data movement
2.  **Compare** hardwired and micro-programmed control unit implementations
3.  **Explain** how pipelining achieves parallelism and the challenges of hazards
4.  **Evaluate** instruction format trade-offs (code density vs performance)
5.  **Apply** addressing modes to solve real programming problems
6.  **Calculate** performance metrics like CPI, throughput, and speedup
"""

st.info(objectives)

st.markdown("---")

# Tips Section
col_tip1, col_tip2 = st.columns(2)

with col_tip1:
    st.success("""
    **💡 Study Tips:**
    - Work through modules in order (1→2→3→4→5)
    - Use the comparison features to understand contrasts
    - Try to predict what will happen before changing settings
    - Complete all quiz questions for mastery
    """)

with col_tip2:
    st.warning("""
    **⚠️ Common Pitfalls:**
    - Don't just watch - interact and experiment!
    - Don't skip the quiz - it solidifies learning
    - Don't rush - visualizations reward careful observation
    - Don't forget to check the "Deep Dive" tabs
    """)

st.markdown("---")

# Footer
st.markdown("""
<div style="text-align: center; color: #888; padding: 20px;">
    <p>Built with ❤️ for Computer Architecture Education</p>
    <p><strong>Instructions:</strong> Use the sidebar (→) to navigate to a specific lab module</p>
</div>
""", unsafe_allow_html=True)
