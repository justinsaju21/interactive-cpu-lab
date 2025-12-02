import streamlit as st
import streamlit.components.v1 as components
from utils import render_pipeline_svg

st.set_page_config(page_title="Pipeline Hazards", page_icon="⚡", layout="wide")

st.title("⚡ Pipelining: The Assembly Line")
st.markdown("**Objective:** Visualize how Hazards (Data & Control) disrupt the ideal flow of a 5-stage pipeline.")

# Session State for Animation
if 'cycle' not in st.session_state:
    st.session_state.cycle = 0
if 'is_running' not in st.session_state:
    st.session_state.is_running = False
if 'max_cycles' not in st.session_state:
    st.session_state.max_cycles = 15

# Sidebar Controls
with st.sidebar:
    st.header("⚙️ Simulation Settings")
    
    scenario = st.selectbox(
        "Execution Mode:",
        ["Non-Pipelined", "Ideal Pipeline", "Data Hazard (RAW)", "Control Hazard (Branch)"],
        help="Choose a scenario to see how the pipeline handles it."
    )
    
    # Map display names to internal names
    scenario_map = {
        "Non-Pipelined": "Non-Pipelined",
        "Ideal Pipeline": "Ideal Case",
        "Data Hazard (RAW)": "Data Hazard",
        "Control Hazard (Branch)": "Control Hazard"
    }
    internal_scenario = scenario_map[scenario]
    
    st.markdown("---")
    st.subheader("🎬 Animation Controls")
    
    col_b1, col_b2 = st.columns(2)
    if col_b1.button("▶️ Play", use_container_width=True):
        st.session_state.is_running = True
    if col_b2.button("⏸️ Pause", use_container_width=True):
        st.session_state.is_running = False
    
    col_b3, col_b4 = st.columns(2)
    if col_b3.button("⏮️ Step Back", use_container_width=True):
        st.session_state.cycle = max(0, st.session_state.cycle - 1)
        st.session_state.is_running = False
    if col_b4.button("⏭️ Step Forward", use_container_width=True):
        st.session_state.cycle = min(st.session_state.max_cycles, st.session_state.cycle + 1)
        st.session_state.is_running = False
    
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.is_running = False
        st.session_state.cycle = 0
    
    # Speed control
    st.markdown("---")
    speed = st.slider("Animation Speed", 1, 10, 5, help="Lower = Slower")
    
    st.markdown("---")
    st.subheader("📊 Performance Metrics")
    
    # Calculate metrics based on scenario
    if internal_scenario == "Non-Pipelined":
        cpi = 5.0
        throughput = 0.20
        speedup = 1.0
    elif internal_scenario == "Ideal Case":
        cpi = 1.0
        throughput = 1.0
        speedup = 5.0
    elif internal_scenario == "Data Hazard":
        cpi = 1.8
        throughput = 0.56
        speedup = 2.8
    else:  # Control Hazard
        cpi = 2.2
        throughput = 0.45
        speedup = 2.3
    
    st.metric("CPI", f"{cpi:.1f}", help="Cycles Per Instruction")
    st.metric("Throughput", f"{throughput:.2f} inst/cycle")
    st.metric("Speedup", f"{speedup:.1f}x", delta=f"{speedup-1:.1f}x vs Non-Pipelined")

# Animation Logic
if st.session_state.is_running:
    if st.session_state.cycle < st.session_state.max_cycles:
        import time
        time.sleep(1.0 / speed)  # Dynamic speed
        st.session_state.cycle += 1
        st.rerun()
    else:
        st.session_state.is_running = False

# Main Content
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader(f"🕰️ Clock Cycle: {st.session_state.cycle}")
    
    # Scrollable container for pipeline diagram
    svg_html = render_pipeline_svg(internal_scenario, st.session_state.cycle)
    components.html(svg_html, height=450, scrolling=False)

with col2:
    st.subheader("📝 Analysis")
    
    if internal_scenario == "Non-Pipelined":
        st.warning("🐢 **Sequential Execution**")
        st.markdown("""
        **Characteristics:**
        - One instruction at a time
        - CPI = 5.0 (Very slow)
        - Hardware underutilized
        - Simple control logic
        
        **Why It's Slow:**
        Each stage sits idle while waiting for the previous instruction to complete all stages.
        """)
    elif internal_scenario == "Ideal Case":
        st.success("🚀 **Maximum Throughput**")
        st.markdown("""
        **Characteristics:**
        - Perfect overlap
        - CPI ≈ 1.0 (Optimal)
        - One instruction/cycle
        - 5x faster than non-pipelined
        
        **Ideal Conditions:**
        - No data dependencies
        - No branches
        - No resource conflicts
        """)
    elif internal_scenario == "Data Hazard":
        st.error("🛑 **Data Hazard (RAW)**")
        st.markdown("""
        **Problem:**
        Instruction I2 needs data produced by I1, but I1 hasn't written it back yet.
        
        **Solution: Stall (Bubble)**
        - Pipeline pauses I2
        - Wait for I1 to reach WB stage
        - Red blocks = wasted cycles
        
        **Impact:** CPI increases to ~1.8
        """)
    elif internal_scenario == "Control Hazard":
        st.warning("🔀 **Control Hazard (Branch)**")
        st.markdown("""
        **Problem:**
        CPU doesn't know if branch is taken until EX stage.
        
        **What Happens:**
        1. Speculatively fetch next instructions
        2. Branch resolves in EX
        3. If branch taken: **Flush** wrong instructions
        
        **Impact:** 
        - Grey blocks = flushed (wasted)
        - CPI increases to ~2.2
        """)

# Educational Section
st.markdown("---")
st.subheader("📚 Understanding Pipelining")

tab1, tab2, tab3 = st.tabs(["💡 Key Concepts", "📈 Performance Comparison", "🎯 Quiz"])

with tab1:
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("#### 🔧 Pipeline Stages")
        st.markdown("""
        1. **IF (Instruction Fetch):** Read instruction from memory
        2. **ID (Instruction Decode):** Decode opcode and read registers
        3. **EX (Execute):** Perform ALU operation
        4. **MEM (Memory Access):** Read/Write to memory
        5. **WB (Write Back):** Write result to register
        """)
    
    with col_b:
        st.markdown("#### ⚠️ Hazard Types")
        st.markdown("""
        **Structural:** Resource conflict (e.g., one memory port)
        
        **Data (RAW):** Read-After-Write dependency
        - Solution: Forwarding or Stalling
        
        **Control:** Branch decision unknown
        - Solution: Prediction or Flush
        """)

with tab2:
    st.markdown("#### Performance Analysis")
    
    import pandas as pd
    comparison_data = {
        'Execution Mode': ['Non-Pipelined', 'Ideal Pipeline', 'Data Hazard', 'Control Hazard'],
        'CPI': [5.0, 1.0, 1.8, 2.2],
        'Throughput (inst/cycle)': [0.20, 1.0, 0.56, 0.45],
        'Speedup': [1.0, 5.0, 2.8, 2.3],
        'Time for 100 inst (cycles)': [500, 104, 180, 220]
    }
    df = pd.DataFrame(comparison_data)
    st.dataframe(df, use_container_width=True)
    
    st.info("💡 **Key Insight:** Even with hazards, pipelining provides 2-3x speedup over sequential execution!")

with tab3:
    st.markdown("#### Test Your Understanding")
    
    q1 = st.radio(
        "**Q1:** In an ideal 5-stage pipeline executing 100 instructions, how many cycles are needed?",
        ["100", "104", "180", "500"],
        help="Think about the startup and steady-state phases"
    )
    if st.button("Check Answer Q1"):
        if q1 == "104":
            st.success("✅ Correct! 5 cycles to fill + 99 cycles (1 per instruction after) = 104")
        else:
            st.error("❌ Incorrect. The first instruction takes 5 cycles to complete, then 1 inst/cycle.")
    
    st.markdown("---")
    
    q2 = st.radio(
        "**Q2:** What is the main benefit of pipelining?",
        ["Reduces latency of individual instructions", "Increases throughput", "Eliminates hazards", "Simplifies hardware"],
    )
    if st.button("Check Answer Q2"):
        if q2 == "Increases throughput":
            st.success("✅ Correct! Pipelining overlaps execution to increase instructions per cycle.")
        else:
            st.error("❌ Incorrect. Pipelining actually increases latency slightly but greatly improves throughput.")

st.info("**Legend:** 🟢 IF=Fetch, 🟢 ID=Decode, 🟢 EX=Execute, 🟢 MEM=Memory, 🟢 WB=WriteBack | 🔴 STALL=Bubble | ⚫ FLUSH=Discarded")
