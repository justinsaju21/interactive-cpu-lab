import streamlit as st
import streamlit.components.v1 as components
from utils import render_bus_svg

st.set_page_config(page_title="Bus Organization", page_icon="🚌", layout="wide")

st.title("🚌 Bus Organization: The Data Highway")
st.markdown("**Objective:** Understand the trade-off between hardware cost (Single Bus) and performance (Multi-Bus).")

# Sidebar Controls
with st.sidebar:
    st.header("⚙️ Architecture Settings")
    bus_type = st.radio(
        "Select Organization:",
        ["Single Bus", "Three Bus"],
        help="Single Bus is cheaper but slower. Three Bus allows parallel transfers."
    )
    
    st.markdown("---")
    st.subheader("📊 Comparison Mode")
    show_comparison = st.checkbox("Show Side-by-Side Comparison", value=False)
    
    st.markdown("---")
    st.subheader("💰 Cost Analysis")
    
    if bus_type == "Single Bus":
        st.metric("Hardware Cost", "Low", help="1 bus, simple multiplexers")
        st.metric("Execution Time", "High", delta="-50% slower", delta_color="inverse")
    else:
        st.metric("Hardware Cost", "High", delta="+150%", delta_color="inverse")
        st.metric("Execution Time", "Low", help="Parallel data movement")

# Main Content
if show_comparison:
    st.subheader("📊 Side-by-Side Comparison")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### Single Bus Organization")
        svg_single = render_bus_svg("Single Bus")
        components.html(svg_single, height=520, scrolling=False)
    
    with col2:
        st.markdown("##### Three Bus Organization")
        svg_three = render_bus_svg("Three Bus")
        components.html(svg_three, height=520, scrolling=False)
else:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🔬 Schematic View")
        svg_html = render_bus_svg(bus_type)
        components.html(svg_html, height=520, scrolling=False)
    
    with col2:
        st.subheader("📝 Analysis")
        
        if bus_type == "Single Bus":
            st.error("🛑 **Bottleneck Detected**")
            st.markdown("""
            **Architecture:**
            - ONE shared bus
            - All components time-share access
            
            **ALU Operation Example (A + B):**
            1. **Cycle 1:** R0 → Bus → ALU Input 1
            2. **Cycle 2:** R1 → Bus → ALU Input 2
            3. **Cycle 3:** ALU computes → Bus → Result
            
            **Total:** 3 cycles
            
            ⚠️ **Collision:** Cannot move R0 and R1 simultaneously!
            """)
        else:
            st.success("✅ **Parallelism Enabled**")
            st.markdown("""
            **Architecture:**
            - THREE dedicated buses
            - Bus A: Source 1
            - Bus B: Source 2
            - Bus C: Result
            
            **ALU Operation Example (A + B):**
            1. **Cycle 1:** 
               - R0 → **Bus A** → ALU Input 1
               - R1 → **Bus B** → ALU Input 2
               - ALU → **Bus C** → Result
            
            **Total:** 1 cycle!
            
            ✨ **3x Faster** for arithmetic operations
            """)

# Educational Tabs
st.markdown("---")
st.subheader("📚 Learning Center")

tab1, tab2, tab3 = st.tabs(["💡 Design Trade-offs", "🔢 Performance Math", "🎯 Quiz"])

with tab1:
    st.markdown("#### Bus Design Trade-offs")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("**Single Bus Advantages:**")
        st.markdown("""
        - ✅ **Low Cost:** Minimal wiring
        - ✅ **Simple Control:** One arbiter
        - ✅ **Flexible:** Any component can communicate
        - ✅ **Easy to Extend:** Add new components easily
        """)
    
    with col_b:
        st.markdown("**Three Bus Advantages:**")
        st.markdown("""
        - ✅ **High Throughput:** Parallel transfers
        - ✅ **ALU Efficiency:** Dual operand fetch
        - ✅ **No Contention:** Dedicated paths
        - ✅ **Pipelining:** Supports overlapped execution
        """)

with tab2:
    st.markdown("#### Performance Calculation")
    
    st.markdown("**Scenario:** Execute 100 ALU operations (each needs 2 operands)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Single Bus:**")
        st.code("""
Cycles per operation = 3
(Fetch A, Fetch B, Store Result)

Total cycles = 100 × 3 = 300
        """)
    
    with col2:
        st.markdown("**Three Bus:**")
        st.code("""
Cycles per operation = 1
(Fetch A & B & Store in parallel)

Total cycles = 100 × 1 = 100
        """)
    
    st.success("**Speedup = 300 / 100 = 3x** for this workload!")

with tab3:
    st.markdown("#### Test Your Understanding")
    
    q1 = st.radio(
        "**Q1:** Why can't a Single Bus transfer R0 and R1 simultaneously?",
        [
            "The bus is too narrow",
            "Only one device can use the bus at a time",
            "The ALU is not fast enough",
            "The registers are locked"
        ]
    )
    if st.button("Check Q1"):
        if q1 == "Only one device can use the bus at a time":
            st.success("✅ Correct! The bus is a shared resource - only one transfer at a time.")
        else:
            st.error("❌ Try again. Think about the fundamental limitation of a shared resource.")
    
    st.markdown("---")
    
    q2 = st.radio(
        "**Q2:** In a Three-Bus system, what is Bus C typically used for?",
        ["Input to ALU", "Output from ALU", "Control signals", "Memory addresses"]
    )
    if st.button("Check Q2"):
        if q2 == "Output from ALU":
            st.success("✅ Correct! Bus C carries the result from the ALU back to registers/memory.")
        else:
            st.error("❌ Incorrect. Bus A and B are inputs, Bus C is the output.")

st.markdown("---")
st.info("**Takeaway:** Adding more buses increases hardware cost (more wires/multiplexers) but significantly improves throughput by allowing simultaneous data transfers.")
