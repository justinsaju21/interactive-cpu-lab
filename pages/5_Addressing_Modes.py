import streamlit as st
import streamlit.components.v1 as components
from utils import render_addressing_mode_svg

st.set_page_config(page_title="Addressing Modes", page_icon="📍", layout="wide")

st.title("📍 Addressing Modes: Finding the Operand")
st.markdown("**Objective:** Visualize how the CPU calculates the **Effective Address (EA)** to locate the actual data.")

# Sidebar
with st.sidebar:
    st.header("⚙️ Mode Settings")
    mode = st.selectbox(
        "Select Addressing Mode:",
        ["Immediate", "Direct", "Indirect", "Register Direct", "Relative", "Indexed", "Base+Offset", "Auto-increment"],
        help="Determines how the address field is interpreted."
    )
    
    st.markdown("---")
    st.subheader("📊 Mode Characteristics")
    
    mode_info = {
        "Immediate": {"mem_access": 0, "speed": "Fastest", "flexibility": "Low"},
        "Direct": {"mem_access": 1, "speed": "Fast", "flexibility": "Medium"},
        "Indirect": {"mem_access": 2, "speed": "Slow", "flexibility": "High"},
        "Register Direct": {"mem_access": 0, "speed": "Fastest", "flexibility": "Medium"},
        "Relative": {"mem_access": 1, "speed": "Fast", "flexibility": "Medium"},
        "Indexed": {"mem_access": 1, "speed": "Fast", "flexibility": "High"},
        "Base+Offset": {"mem_access": 1, "speed": "Fast", "flexibility": "High"},
        "Auto-increment": {"mem_access": 1, "speed": "Fast", "flexibility": "High"}
    }
    
    current = mode_info[mode]
    st.metric("Memory Accesses", current['mem_access'], help="How many times memory is read")
    st.metric("Speed", current['speed'])
    st.metric("Flexibility", current['flexibility'])

# Main Content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔬 Data Flow Visualization")
    svg_html = render_addressing_mode_svg(mode)
    components.html(svg_html, height=520, scrolling=False)

with col2:
    st.subheader("📝 Details")
    
    if mode == "Immediate":
        st.success("⚡ **Immediate Addressing**")
        st.markdown("""
        **Concept:** Operand IS the address field
        
        **Syntax:** `MOV R1, #5`
        
        **Use Cases:**
        - Constants (`PI = 3.14`)
        - Initialization (`counter = 0`)
        - Flags (`status = 1`)
        
        **Pros:**
        - ✅ **Fastest** (no memory access)
        - ✅ Simple hardware
        
        **Cons:**
        - ❌ Limited to small constants
        - ❌ Cannot modify at runtime
        """)
    elif mode == "Direct":
        st.info("🔗 **Direct Addressing**")
        st.markdown("""
        **Concept:** Address field = Memory address
        
        **Syntax:** `MOV R1, [100]`
        
        **Use Cases:**
        - Global variables
        - Fixed memory locations
        - I/O device registers
        
        **Pros:**
        - ✅ Simple and fast
        - ✅ Good for static data
        
        **Cons:**
        - ❌ Limited address space (depends on field size)
        - ❌ Not suitable for arrays
        """)
    elif mode == "Indirect":
        st.warning("🐢 **Indirect Addressing**")
        st.markdown("""
        **Concept:** Address field → Pointer → Actual data
        
        **Syntax:** `MOV R1, [[100]]` or `MOV R1, @100`
        
        **Use Cases:**
        - **Pointers** in C/C++
        - Dynamic memory
        - Passing by reference
        - Implementing data structures
        
        **Pros:**
        - ✅ **Very flexible**
        - ✅ Can access any memory location
        - ✅ Essential for high-level languages
        
        **Cons:**
        - ❌ **Slowest** (2 memory accesses)
        - ❌ Complex control logic
        """)
    elif mode == "Register Direct":
        st.success("⚡ **Register Direct Addressing**")
        st.markdown("""
        **Concept:** Operand IS a register.
        
        **Syntax:** `MOV R1, R2`
        
        **Use Cases:**
        - Moving data between registers
        - Arithmetic (e.g., `ADD R1, R2`)
        - Fastest possible access
        
        **Pros:**
        - ✅ **Fastest** (No memory access)
        - ✅ Very short instruction
        
        **Cons:**
        - ❌ Limited number of registers
        """)
    elif mode == "Relative":
        st.info("📍 **Relative Addressing**")
        st.markdown("""
        **Concept:** EA = PC + Offset
        
        **Syntax:** `JMP +10` or `BEQ LABEL`
        
        **Use Cases:**
        - **Branches** and jumps
        - Position-independent code
        - Relocatable programs
        
        **Pros:**
        - ✅ **Compact** code
        - ✅ Enables relocatable executables
        - ✅ Essential for OS loaders
        
        **Cons:**
        - ❌ Limited range (offset size)
        """)
    elif mode == "Indexed":
        st.info("🔢 **Indexed Addressing**")
        st.markdown("""
        **Concept:** EA = Base + Index Register
        
        **Syntax:** `MOV R1, Array[i]`
        
        **Use Cases:**
        - **Array access**
        - Loop iterations
        - Table lookups
        - String processing
        
        **Pros:**
        - ✅ **Perfect for arrays**
        - ✅ Efficient loops
        - ✅ Hardware support in most CPUs
        
        **Cons:**
        - ❌ Requires index register management
        """)
    elif mode == "Base+Offset":
        st.info("🏗️ **Base + Offset Addressing**")
        st.markdown("""
        **Concept:** EA = Base Register + Constant Offset
        
        **Syntax:** `LDR R1, [R2, #4]`
        
        **Use Cases:**
        - **Struct/Object access** (Base=Object Ptr, Offset=Field)
        - Local variables (Base=Frame Ptr)
        - Stack access
        
        **Pros:**
        - ✅ Perfect for data structures
        - ✅ Essential for compilers
        
        **Cons:**
        - ❌ Slightly complex EA calc
        """)
    elif mode == "Auto-increment":
        st.warning("🔄 **Auto-increment Addressing**")
        st.markdown("""
        **Concept:** EA = (R), then R = R + size
        
        **Syntax:** `LDR R1, [R2]+`
        
        **Use Cases:**
        - **Stepping through arrays**
        - Pushing/Popping stacks
        - String copy loops
        
        **Pros:**
        - ✅ Reduces instruction count (Access + Inc in one)
        - ✅ Very efficient for loops
        
        **Cons:**
        - ❌ Side effect on register can be confusing
        """)

# Educational Tabs
st.markdown("---")
st.subheader("📚 Deep Dive into Addressing")

tab1, tab2, tab3 = st.tabs(["📊 Comparison Table", "💻 Code Examples", "🎯 Quiz"])

with tab1:
    st.markdown("#### Comprehensive Comparison")
    
    import pandas as pd
    comparison = {
        'Mode': ['Immediate', 'Direct', 'Indirect', 'Relative', 'Indexed'],
        'Formula': ['EA = None', 'EA = A', 'EA = M[A]', 'EA = PC + A', 'EA = A + XR'],
        'Mem Access': [0, 1, 2, 1, 1],
        'Speed': ['⚡⚡⚡', '⚡⚡', '⚡', '⚡⚡', '⚡⚡'],
        'Flexibility': ['Low', 'Medium', 'High', 'Medium', 'High'],
        'Best For': ['Constants', 'Globals', 'Pointers', 'Branches', 'Arrays']
    }
    df = pd.DataFrame(comparison)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("#### Performance Impact")
    st.code("""
Assuming memory access = 10ns, ALU operation = 1ns:

Immediate:  Total = 1ns (ALU only)
Direct:     Total = 11ns (1 memory + ALU)
Indirect:   Total = 21ns (2 memory + ALU)
Relative:   Total = 12ns (1 memory + 1 add + ALU)
Indexed:    Total = 12ns (1 memory + 1 add + ALU)
    """)

with tab2:
    st.markdown("#### Real-World Code Examples")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("**C Code:**")
        st.code("""
int x = 10;         // Direct
int *ptr = &x;      // Indirect
int arr[5] = {0};   // Indexed

arr[2] = *ptr + x;
        """, language="c")
    
    with col_b:
        st.markdown("**Assembly (ARM-like):**")
        st.code("""
MOV R1, #10         ; Immediate
STR R1, [x]         ; Direct
LDR R2, [ptr]       ; Indirect
ADD R3, R1, R2      ; R3 = x + *ptr
STR R3, [arr, #8]   ; Indexed (arr[2])
        """, language="asm")
    
    st.markdown("---")
    
    st.markdown("**Array Traversal Example:**")
    col_c, col_d = st.columns(2)
    
    with col_c:
        st.code("""
// C code
for(int i=0; i<10; i++) {
    sum += arr[i];
}
        """, language="c")
    
    with col_d:
        st.code("""
; Assembly (Indexed mode)
    MOV R0, #0      ; sum = 0
    MOV R1, #0      ; i = 0
LOOP:
    LDR R2, [arr,R1]; Load arr[i]
    ADD R0, R0, R2  ; sum += arr[i]
    ADD R1, R1, #4  ; i++ (4-byte int)
    CMP R1, #40     ; i < 10?
    BLT LOOP
        """, language="asm")

with tab3:
    st.markdown("#### Knowledge Assessment")
    
    q1 = st.radio(
        "**Q1:** Which addressing mode is FASTEST?",
        ["Immediate", "Direct", "Indirect", "Indexed"]
    )
    if st.button("Check Q1"):
        if q1 == "Immediate":
            st.success("✅ Correct! No memory access needed - operand is in the instruction.")
        else:
            st.error("❌ Immediate has zero memory accesses!")
    
    st.markdown("---")
    
    q2 = st.radio(
        "**Q2:** Which mode is used for implementing pointers in C?",
        ["Immediate", "Direct", "Indirect", "Relative"]
    )
    if st.button("Check Q2"):
        if q2 == "Indirect":
            st.success("✅ Correct! Pointers store addresses that point to data → Indirect addressing.")
        else:
            st.error("❌ Think about how `*ptr` works in C...")
    
    st.markdown("---")
    
    q3 = st.radio(
        "**Q3:** For `arr[i] = 5` where `i` is a variable, which mode is used?",
        ["Immediate", "Direct", "Indexed", "Relative"]
    )
    if st.button("Check Q3"):
        if q3 == "Indexed":
            st.success("✅ Correct! Array access with variable index uses Indexed mode (Base + Index).")
        else:
            st.error("❌ Direct can't handle variable indices!")
    
    st.markdown("---")
    
    q4 = st.radio(
        "**Q4:** Branch instructions like `JMP +100` typically use:",
        ["Immediate", "Direct", "Relative", "Indexed"]
    )
    if st.button("Check Q4"):
        if q4 == "Relative":
            st.success("✅ Correct! Branches use PC-relative addressing for position-independent code.")
        else:
            st.error("❌ Relative addressing is essential for branching!")

st.markdown("---")
st.info("💡 **Pro Tip:** Modern CPUs support multiple addressing modes in a single instruction! Example: `MOV [Base + Index*4 + Offset], Constant` combines Indexed, Relative, and Immediate!")
