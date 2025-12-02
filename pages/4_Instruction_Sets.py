import streamlit as st
import streamlit.components.v1 as components
from utils import render_instruction_format_svg

st.set_page_config(page_title="Instruction Formats", page_icon="📝", layout="wide")

st.title("📝 Instruction Formats & Architectures")
st.markdown("**Objective:** Understand how the number of operands affects instruction encoding, performance, and code density.")

# Sidebar
with st.sidebar:
    st.header("⚙️ Format Settings")
    format_type = st.radio(
        "Select Format:",
        ["3-Address", "2-Address", "1-Address", "0-Address"],
        help="Determines how many operands are explicitly specified in the instruction."
    )
    
    st.markdown("---")
    st.subheader("📊 Format Comparison")
    
    format_metrics = {
        "3-Address": {"bits": 32, "regs": "Many", "code_density": "Low"},
        "2-Address": {"bits": 24, "regs": "Many", "code_density": "Medium"},
        "1-Address": {"bits": 16, "regs": "ACC", "code_density": "High"},
        "0-Address": {"bits": 8, "regs": "Stack", "code_density": "Very High"}
    }
    
    current = format_metrics[format_type]
    st.metric("Instruction Size", f"{current['bits']} bits")
    st.metric("Register Model", current['regs'])
    st.metric("Code Density", current['code_density'])

# Main Content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔬 Architecture View")
    svg_html = render_instruction_format_svg(format_type)
    components.html(svg_html, height=470, scrolling=False)

with col2:
    st.subheader("📊 Analysis")
    
    if format_type == "3-Address":
        st.info("ℹ️ **General Purpose Registers**")
        st.markdown("""
        **Example:** `ADD R1, R2, R3`
        
        **Advantages:**
        - ✅ Most flexible
        - ✅ Preserves operands
        - ✅ Efficient for expressions
        
        **Disadvantages:**
        - ❌ Long instruction word
        - ❌ More instruction fetch time
        
        **For `C = A + B`:**
        ```
        ADD R3, R1, R2  ; 1 instruction
        ```
        """)
    elif format_type == "2-Address":
        st.info("ℹ️ **General Purpose Registers**")
        st.markdown("""
        **Example:** `ADD R1, R2`
        
        **Advantages:**
        - ✅ Balanced design
        - ✅ Most common (x86)
        - ✅ Moderate instruction size
        
        **Disadvantages:**
        - ❌ Destroys source operand
        - ❌ May need MOV first
        
        **For `C = A + B`:**
        ```
        MOV R1, A    ; Load A
        ADD R1, B    ; R1 = R1 + B
        MOV C, R1    ; Store result
        ```
        **Total: 3 instructions**
        """)
    elif format_type == "1-Address":
        st.info("ℹ️ **Accumulator Based**")
        st.markdown("""
        **Example:** `ADD M[X]`
        
        **Advantages:**
        - ✅ Short instructions
        - ✅ Simple hardware
        - ✅ Good code density
        
        **Disadvantages:**
        - ❌ Accumulator bottleneck
        - ❌ More memory traffic
        
        **For `C = A + B`:**
        ```
        LDA A        ; ACC ← M[A]
        ADD B        ; ACC ← ACC + M[B]
        STA C        ; M[C] ← ACC
        ```
        **Total: 3 instructions**
        """)
    elif format_type == "0-Address":
        st.info("ℹ️ **Stack Architecture**")
        st.markdown("""
        **Example:** `ADD` (pops 2, pushes 1)
        
        **Advantages:**
        - ✅ Smallest instructions
        - ✅ Best code density
        - ✅ Simple compilers
        
        **Disadvantages:**
        - ❌ More instructions needed
        - ❌ Stack management overhead
        
        **For `C = A + B`:**
        ```
        PUSH A       ; Push A onto stack
        PUSH B       ; Push B onto stack
        ADD          ; Pop, add, push result
        POP C        ; Pop result to C
        ```
        **Total: 4 instructions**
        """)

# Educational Tabs
st.markdown("---")
st.subheader("📚 Instruction Set Architecture")

tab1, tab2, tab3 = st.tabs(["📊 Comparative Analysis", "🧮 Code Example", "🎯 Quiz"])

with tab1:
    st.markdown("#### Detailed Comparison")
    
    import pandas as pd
    comparison = {
        'Format': ['3-Address', '2-Address', '1-Address', '0-Address'],
        'Instruction Length': ['Long (32-bit)', 'Medium (24-bit)', 'Short (16-bit)', 'Shortest (8-bit)'],
        'Instructions for A+B': [1, 2-3, 3, 4],
        'Memory Accesses': ['Low', 'Medium', 'High', 'Very High'],
        'Register Pressure': ['Low', 'Medium', 'High (1 reg)', 'None (stack)'],
        'Example CPUs': ['MIPS, ARM', 'x86, 68k', 'Old 8-bit CPUs', 'JVM, Forth']
    }
    df = pd.DataFrame(comparison)
    st.dataframe(df, use_container_width=True, hide_index=True)

with tab2:
    st.markdown("#### Code Density Comparison")
    st.markdown("**Expression:** `D = (A + B) * (C - E)`")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("**3-Address (RISC):**")
        st.code("""
ADD R1, RA, RB    ; R1 = A + B
SUB R2, RC, RE    ; R2 = C - E  
MUL RD, R1, R2    ; D = R1 * R2

Total: 3 instructions
      12 bytes (4 each)
        """)
        
        st.markdown("**1-Address (Accumulator):**")
        st.code("""
LDA A      ; ACC = A
ADD B      ; ACC = ACC + B
STA TEMP   ; Save A+B
LDA C      ; ACC = C
SUB E      ; ACC = ACC - E
MUL TEMP   ; ACC = ACC * TEMP
STA D      ; D = ACC

Total: 7 instructions
      14 bytes (2 each)
        """)
    
    with col_b:
        st.markdown("**2-Address (x86-style):**")
        st.code("""
MOV R1, A      ; R1 = A
ADD R1, B      ; R1 = R1 + B
MOV R2, C      ; R2 = C
SUB R2, E      ; R2 = R2 - E
MUL R1, R2     ; R1 = R1 * R2
MOV D, R1      ; D = R1

Total: 6 instructions
      18 bytes (3 each)
        """)
        
        st.markdown("**0-Address (Stack):**")
        st.code("""
PUSH A
PUSH B
ADD        ; TOS = A + B
PUSH C
PUSH E
SUB        ; TOS = C - E
MUL        ; TOS = (A+B)*(C-E)
POP D

Total: 8 instructions
      8 bytes (1 each)
        """)
    
    st.success("**Winner for code density:** 0-Address (Stack) with only 8 bytes!")
    st.warning("**Winner for performance:** 3-Address (fewest instructions, most parallelism)")

with tab3:
    st.markdown("#### Test Your Knowledge")
    
    q1 = st.radio(
        "**Q1:** Which architecture has the BEST code density (smallest program size)?",
        ["3-Address", "2-Address", "1-Address", "0-Address"]
    )
    if st.button("Check Q1"):
        if q1 == "0-Address":
            st.success("✅ Correct! Stack architectures have the smallest instructions (opcode only).")
        else:
            st.error("❌ More operand fields = larger instructions.")
    
    st.markdown("---")
    
    q2 = st.radio(
        "**Q2:** Which architecture is most common in modern desktop CPUs (x86, x64)?",
        ["3-Address", "2-Address", "1-Address", "0-Address"]
    )
    if st.button("Check Q2"):
        if q2 == "2-Address":
            st.success("✅ Correct! x86 uses 2-address format (e.g., `ADD EAX, EBX`).")
        else:
            st.error("❌ Modern CISC CPUs like Intel/AMD use 2-address.")
    
    st.markdown("---")
    
    q3 = st.radio(
        "**Q3:** Which architecture would need the MOST instructions to compute `Y = (A+B)*(C+D)`?",
        ["3-Address", "2-Address", "1-Address", "0-Address"]
    )
    if st.button("Check Q3"):
        if q3 == "0-Address":
            st.success("✅ Correct! Stack needs PUSH, PUSH, ADD for each sub-expression (10+ instructions).")
        else:
            st.error("❌ Stack machines need many PUSH/POP operations.")

st.markdown("---")
st.info("**💡 Insight:** Modern CPUs often use a 2-address or 3-address format externally but internally convert to micro-ops (often 3-address) for out-of-order execution!")
