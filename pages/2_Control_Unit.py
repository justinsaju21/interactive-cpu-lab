import streamlit as st
import streamlit.components.v1 as components
from utils import render_control_svg

st.set_page_config(page_title="Control Unit Design", page_icon="🧠", layout="wide")

st.title("🧠 Control Unit: The Brain of the CPU")
st.markdown("**Objective:** Compare Hardwired (Circuit) vs. Micro-programmed (ROM) control signal generation.")

# Sidebar Controls
with st.sidebar:
    st.header("⚙️ Control Settings")
    
    control_type = st.radio(
        "Implementation Strategy:",
        ["Hardwired", "Micro-programmed"],
        help="Hardwired uses logic gates. Micro-programmed uses lookup tables."
    )
    
    instruction = st.selectbox(
        "Current Instruction:",
        ["ADD", "LOAD", "STORE", "MUL", "DIV", "JMP", "CMP", "AND", "OR"],
        help="Select an instruction to see how the control unit generates signals for it."
    )
    
    st.markdown("---")
    st.subheader("⚖️ Design Comparison")
    
    if control_type == "Hardwired":
        st.metric("Speed", "Very Fast", delta="1 cycle", help="Direct logic gates")
        st.metric("Flexibility", "Low", delta_color="inverse", help="Hard to modify")
        st.metric("Complexity", "High", delta_color="inverse", help="Exponential with ISA size")
    else:
        st.metric("Speed", "Slower", delta="+2-3 cycles", delta_color="inverse")
        st.metric("Flexibility", "High", delta="+100%", help="Easy to update ROM")
        st.metric("Complexity", "Low", help="Structured design")

# Main Content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔬 Internal Logic View")
    svg_html = render_control_svg(instruction, control_type)
    components.html(svg_html, height=520, scrolling=False)

with col2:
    st.subheader("📝 Analysis")
    
    if control_type == "Hardwired":
        st.info("⚡ **Hardwired Control**")
        st.markdown(f"""
        **For {instruction} Instruction:**
        
        **Process:**
        1. Opcode enters decoder
        2. Combinational logic activates
        3. Control signals generated instantly
        4. No memory access needed
        
        **Characteristics:**
        - Speed: **Extremely Fast** ⚡
        - Modification: **Difficult** (Physical rewiring)
        - Best for: RISC architectures
        """)
    else:
        st.info("💾 **Micro-programmed Control**")
        st.markdown(f"""
        **For {instruction} Instruction:**
        
        **Process:**
        1. Opcode → Control Address Register
        2. Look up row in Control Memory (ROM)
        3. Read micro-instruction bits
        4. Output control signals
        
        **Characteristics:**
        - Speed: **Slower** (Memory access)
        - Modification: **Easy** (Update ROM)
        - Best for: CISC architectures
        """)
    
    st.markdown("---")
    st.markdown(f"**Active Signals for {instruction}:**")
    
    signal_map = {
        "ADD": "ALU_ENABLE = 1\nREG_READ = 1\nREG_WRITE = 1\nALU_OP = ADD",
        "LOAD": "MEM_READ = 1\nREG_WRITE = 1\nALU_ENABLE = 0\nMEM_ADDR_SRC = IR",
        "STORE": "MEM_WRITE = 1\nREG_READ = 1\nALU_ENABLE = 0\nMEM_DATA_SRC = REG",
        "MUL": "ALU_ENABLE = 1\nREG_READ = 1\nREG_WRITE = 1\nALU_OP = MUL\nMULT_CYCLES = 4",
        "DIV": "ALU_ENABLE = 1\nREG_READ = 1\nREG_WRITE = 1\nALU_OP = DIV\nDIV_CYCLES = 8",
        "JMP": "PC_WRITE = 1\nPC_SRC = IR\nALU_ENABLE = 0",
        "CMP": "ALU_ENABLE = 1\nREG_READ = 1\nALU_OP = SUB\nFLAG_UPDATE = 1\nREG_WRITE = 0",
        "AND": "ALU_ENABLE = 1\nREG_READ = 1\nREG_WRITE = 1\nALU_OP = AND",
        "OR": "ALU_ENABLE = 1\nREG_READ = 1\nREG_WRITE = 1\nALU_OP = OR"
    }
    
    st.code(signal_map[instruction], language="text")

# Educational Tabs
st.markdown("---")
st.subheader("📚 Deep Dive")

tab1, tab2, tab3 = st.tabs(["🏗️ Architecture Comparison", "🔢 Signal Timing", "🎯 Quiz"])

with tab1:
    st.markdown("#### Detailed Comparison Table")
    
    import pandas as pd
    comparison = {
        'Aspect': ['Speed', 'Flexibility', 'Cost', 'Complexity', 'Preferred ISA', 'Example CPUs'],
        'Hardwired': [
            '⚡ Very Fast (1-2 ns)',
            '❌ Low (Requires redesign)',
            '💰 Low initially, High for changes',
            '🔴 High (Exponential scaling)',
            'RISC (ARM, MIPS)',
            'ARM Cortex-A, RISC-V'
        ],
        'Micro-programmed': [
            '🐢 Slower (5-10 ns)',
            '✅ High (ROM update)',
            '💰💰 Medium (ROM cost)',
            '🟢 Low (Structured)',
            'CISC (x86)',
            'Intel 8086, Motorola 68k'
        ]
    }
    df = pd.DataFrame(comparison)
    st.dataframe(df, use_container_width=True, hide_index=True)

with tab2:
    st.markdown("#### Control Signal Timing Diagram")
    
    st.markdown(f"**Instruction: {instruction}**")
    
    if control_type == "Hardwired":
        st.code("""
Clock Cycle:  |  1  |  2  |  3  |
---------------------------------
Fetch         |█████|     |     |
Decode        |     |█████|     |
Execute       |     |     |█████|
Control Delay |  <1ns propagation delay>
        """)
        st.caption("Hardwired control has negligible delay - signals appear within the same cycle")
    else:
        st.code("""
Clock Cycle:  |  1  |  2  |  3  |  4  |
-----------------------------------------
Fetch         |█████|     |     |     |
Decode        |     |█████|     |     |
ROM Access    |     |     |█████|     |
Execute       |     |     |     |█████|
Control Delay |     |  ROM read latency  |
        """)
        st.caption("Micro-programmed control requires a ROM access, adding 1-2 cycles")

with tab3:
    st.markdown("#### Knowledge Check")
    
    q1 = st.radio(
        "**Q1:** Why is hardwired control faster than micro-programmed?",
        [
            "It uses faster logic gates",
            "It doesn't require memory access",
            "It has fewer transistors",
            "It uses parallel processing"
        ]
    )
    if st.button("Check Q1"):
        if q1 == "It doesn't require memory access":
            st.success("✅ Correct! Direct combinational logic is faster than reading from ROM.")
        else:
            st.error("❌ The key difference is avoiding the ROM access latency.")
    
    st.markdown("---")
    
    q2 = st.radio(
        "**Q2:** Which control type is better for a CPU that needs frequent instruction set updates?",
        ["Hardwired", "Micro-programmed", "Both are equal", "Neither"]
    )
    if st.button("Check Q2"):
        if q2 == "Micro-programmed":
            st.success("✅ Correct! Micro-programmed control allows easy updates by changing ROM contents.")
        else:
            st.error("❌ Hardwired control requires physical circuit changes - very difficult!")
    
    st.markdown("---")
    
    q3 = st.radio(
        "**Q3:** Modern CPUs often use:",
        [
            "Only hardwired control",
            "Only micro-programmed control",
            "A hybrid approach",
            "Neither - they use FPGAs"
        ]
    )
    if st.button("Check Q3"):
        if q3 == "A hybrid approach":
            st.success("✅ Correct! Simple instructions use hardwired, complex ones use micro-code.")
        else:
            st.error("❌ Hybrid approaches combine the benefits of both techniques.")

st.markdown("---")
st.info("**💡 Real-World:** Intel x86 CPUs (CISC) use micro-code for complex instructions but decode simple instructions like ADD/MOV using hardwired logic for speed.")
