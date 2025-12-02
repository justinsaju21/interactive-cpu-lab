import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from cpu_logic import EducationalCPU
from visualizer import render_cpu_svg

# Page Config
st.set_page_config(layout="wide", page_title="Visual CPU Simulator", page_icon="🖥️")

# Custom CSS
st.markdown("""
<style>
    .stTextArea textarea {
        font-family: 'Courier New', monospace;
        font-size: 14px;
    }
    .stage-card {
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        color: white;
        font-weight: bold;
    }
    .fetch-stage { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
    .decode-stage { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
    .execute-stage { background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'cpu' not in st.session_state:
    st.session_state.cpu = EducationalCPU()
if 'code' not in st.session_state:
    st.session_state.code = """LDA #10
ADD #5
STA 0
HLT"""
if 'active_state' not in st.session_state:
    st.session_state.active_state = {'paths': [], 'components': [], 'explanation': 'Ready', 'mode': 'direct', 'stage_name': ''}
if 'execution_log' not in st.session_state:
    st.session_state.execution_log = []

cpu = st.session_state.cpu

# Header
st.title("🖥️ Visual CPU Simulator - Educational Edition")
st.markdown("**Learn CPU architecture through interactive visualization**")

# Sidebar
with st.sidebar:
    st.header("📝 Assembly Editor")
    
    # Quick Examples
    st.subheader("Quick Examples")
    col1, col2 = st.columns(2)
    
    if col1.button("➕ Addition", use_container_width=True):
        st.session_state.code = """LDA #10
ADD #5
STA 0
HLT"""
        cpu.reset()
        st.session_state.execution_log = []
        st.rerun()
    
    if col2.button("🔁 Loop", use_container_width=True):
        st.session_state.code = """LDA #0
STA 10
LOOP:
LDA 10
ADD #1
STA 10
SUB #5
JZ DONE
JMP LOOP
DONE:
HLT"""
        cpu.reset()
        st.session_state.execution_log = []
        st.rerun()
    
    if col1.button("📍 Addressing Demo", use_container_width=True):
        st.session_state.code = """LDA #20
STA 5
LDA 5
ADD #10
HLT"""
        cpu.reset()
        st.session_state.execution_log = []
        st.rerun()
    
    if col2.button("🔢 Counter", use_container_width=True):
        st.session_state.code = """LDA #0
LOOP:
ADD #1
SUB #10
JZ DONE
JMP LOOP
DONE:
HLT"""
        cpu.reset()
        st.session_state.execution_log = []
        st.rerun()
    
    # Code Editor
    st.markdown("---")
    code_input = st.text_area("Your Code", value=st.session_state.code, height=250, key="code_editor")
    st.session_state.code = code_input
    
    # Assemble Button
    if st.button("🔧 Assemble", use_container_width=True, type="primary"):
        try:
            cpu.reset()
            cpu.assemble(st.session_state.code)
            st.session_state.execution_log = []
            st.success(f"✅ Assembled {len(cpu.program)} instructions")
        except Exception as e:
            st.error(f"❌ Assembly Error: {e}")
    
    st.markdown("---")
    
    # Instruction Reference
    with st.expander("📖 Instruction Reference"):
        st.markdown("""
**Addressing Modes:**
- `#` = **Immediate** (use value directly)
  - Example: `LDA #5` loads the number 5
- No `#` = **Direct** (use value from memory)
  - Example: `LDA 5` loads value from RAM address 5

**Instructions:**
- `LDA #5` / `LDA 5` - Load into ACC
- `STA 5` - Store ACC to RAM[5]
- `ADD #3` / `ADD 3` - Add to ACC
- `SUB #2` / `SUB 2` - Subtract from ACC
- `JMP LABEL` - Unconditional jump
- `JZ LABEL` - Jump if zero flag set
- `HLT` - Stop execution
        """)

# Main Tabs for Different Teaching Modes
tab1, tab2, tab3, tab4 = st.tabs([
    "🎯 Normal Execution", 
    "🔄 Pipeline Stages", 
    "📍 Addressing Modes",
    "📚 Instruction Set"
])

# TAB 1: Normal Execution
with tab1:
    col_viz, col_control = st.columns([2, 1])
    
    with col_viz:
        st.subheader("🔬 CPU Visualization")
        try:
            svg_html = render_cpu_svg(cpu, st.session_state.active_state, "normal")
            components.html(svg_html, height=520, scrolling=False)
        except Exception as e:
            st.error(f"Visualization Error: {e}")
    
    with col_control:
        st.subheader("🎮 Controls")
        
        col_btn1, col_btn2 = st.columns(2)
        
        if col_btn1.button("▶️ Step", use_container_width=True, type="primary", key="step_normal"):
            if not hasattr(cpu, 'program') or not cpu.program:
                try:
                    cpu.assemble(st.session_state.code)
                except Exception as e:
                    st.error(f"Assembly Error: {e}")
            
            if not cpu.halted:
                st.session_state.active_state = cpu.step()
                st.session_state.execution_log.append({
                    'PC': cpu.pc - 1,
                    'Instruction': cpu.ir,
                    'ACC': cpu.acc,
                    'ZF': cpu.zf
                })
                st.rerun()
        
        if col_btn2.button("⏩ Run All", use_container_width=True, key="run_normal"):
            if not hasattr(cpu, 'program') or not cpu.program:
                try:
                    cpu.assemble(st.session_state.code)
                except Exception as e:
                    st.error(f"Assembly Error: {e}")
            
            steps = 0
            while not cpu.halted and steps < 1000:
                st.session_state.active_state = cpu.step()
                st.session_state.execution_log.append({
                    'PC': cpu.pc - 1,
                    'Instruction': cpu.ir,
                    'ACC': cpu.acc,
                    'ZF': cpu.zf
                })
                steps += 1
            st.rerun()
        
        if st.button("🔄 Reset", use_container_width=True, key="reset_normal"):
            cpu.reset()
            st.session_state.active_state = {'paths': [], 'components': [], 'explanation': 'Reset', 'mode': 'direct'}
            st.session_state.execution_log = []
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📊 Current State")
        
        explanation = st.session_state.active_state.get('explanation', 'Ready')
        st.info(explanation)
        
        col_r1, col_r2 = st.columns(2)
        col_r1.metric("PC", cpu.pc)
        col_r2.metric("ACC", cpu.acc)
        
        col_r3, col_r4 = st.columns(2)
        col_r3.metric("ZF", "✅" if cpu.zf else "❌")
        col_r4.metric("Status", "⏸️" if cpu.halted else "▶️")

# TAB 2: Pipeline Stages
with tab2:
    st.markdown("### 🔄 Understanding the 3-Stage Pipeline")
    st.markdown("**Each instruction goes through 3 stages: FETCH → DECODE → EXECUTE**")
    
    col_viz2, col_info2 = st.columns([2, 1])
    
    with col_viz2:
        try:
            svg_html = render_cpu_svg(cpu, st.session_state.active_state, "pipeline")
            components.html(svg_html, height=520, scrolling=False)
        except Exception as e:
            st.error(f"Visualization Error: {e}")
    
    with col_info2:
        st.subheader("🎮 Pipeline Controls")
        
        if st.button("▶️ Next Stage", use_container_width=True, type="primary", key="step_pipeline"):
            if not hasattr(cpu, 'program') or not cpu.program:
                try:
                    cpu.assemble(st.session_state.code)
                except Exception as e:
                    st.error(f"Assembly Error: {e}")
            
            if not cpu.halted:
                st.session_state.active_state = cpu.step_pipeline()
                st.rerun()
        
        if st.button("🔄 Reset", use_container_width=True, key="reset_pipeline"):
            cpu.reset()
            st.session_state.active_state = {'paths': [], 'components': [], 'explanation': 'Reset', 'stage_name': ''}
            st.rerun()
        
        st.markdown("---")
        
        # Pipeline Stage Explanation
        stage_name = st.session_state.active_state.get('stage_name', '')
        explanation = st.session_state.active_state.get('explanation', '')
        
        if stage_name == "FETCH":
            st.markdown(f'<div class="stage-card fetch-stage">STAGE 1: FETCH</div>', unsafe_allow_html=True)
            st.markdown("""
            **What happens:**
            1. PC points to next instruction
            2. Instruction fetched from RAM
            3. Loaded into IR
            4. PC incremented
            """)
        elif stage_name == "DECODE":
            st.markdown(f'<div class="stage-card decode-stage">STAGE 2: DECODE</div>', unsafe_allow_html=True)
            st.markdown("""
            **What happens:**
            1. Control Unit reads IR
            2. Identifies opcode
            3. Determines addressing mode
            4. Prepares for execution
            """)
        elif stage_name == "EXECUTE":
            st.markdown(f'<div class="stage-card execute-stage">STAGE 3: EXECUTE</div>', unsafe_allow_html=True)
            st.markdown("""
            **What happens:**
            1. Perform the operation
            2. Access memory if needed
            3. Update registers
            4. Set flags (ZF)
            """)
        
        st.info(explanation)

# TAB 3: Addressing Modes
with tab3:
    st.markdown("### 📍 Immediate vs Direct Addressing")
    
    col_viz3, col_info3 = st.columns([2, 1])
    
    with col_viz3:
        try:
            svg_html = render_cpu_svg(cpu, st.session_state.active_state, "addressing")
            components.html(svg_html, height=520, scrolling=False)
        except Exception as e:
            st.error(f"Visualization Error: {e}")
    
    with col_info3:
        st.subheader("🎮 Controls")
        
        if st.button("▶️ Step", use_container_width=True, type="primary", key="step_addressing"):
            if not hasattr(cpu, 'program') or not cpu.program:
                try:
                    cpu.assemble(st.session_state.code)
                except Exception as e:
                    st.error(f"Assembly Error: {e}")
            
            if not cpu.halted:
                st.session_state.active_state = cpu.step()
                st.rerun()
        
        if st.button("🔄 Reset", use_container_width=True, key="reset_addressing"):
            cpu.reset()
            st.session_state.active_state = {'paths': [], 'components': [], 'explanation': 'Reset', 'mode': 'direct'}
            st.rerun()
        
        st.markdown("---")
        
        mode = st.session_state.active_state.get('mode', 'direct')
        
        if mode == 'immediate':
            st.markdown("""
            ### 🟣 IMMEDIATE MODE
            
            **Syntax:** `LDA #5`
            
            **Data Flow:**
            - Value comes from **Instruction Register**
            - **No memory access** needed
            - Faster execution
            - Used for constants
            
            **Color:** Magenta paths
            """)
        else:
            st.markdown("""
            ### 🔵 DIRECT MODE
            
            **Syntax:** `LDA 5`
            
            **Data Flow:**
            - Value comes from **RAM**
            - Memory address specified
            - Requires memory access
            - Used for variables
            
            **Color:** Cyan paths
            """)
        
        explanation = st.session_state.active_state.get('explanation', '')
        st.info(explanation)

# TAB 4: Instruction Set
with tab4:
    st.markdown("### 📚 Complete Instruction Set Architecture")
    
    col_inst1, col_inst2 = st.columns(2)
    
    with col_inst1:
        st.markdown("#### Data Transfer Instructions")
        
        with st.expander("LDA - Load Accumulator"):
            st.markdown("""
            **Immediate:** `LDA #value`
            - Loads literal value into ACC
            - Example: `LDA #10` → ACC = 10
            
            **Direct:** `LDA address`
            - Loads value from memory into ACC
            - Example: `LDA 5` → ACC = RAM[5]
            
            **Flags:** None affected
            """)
        
        with st.expander("STA - Store Accumulator"):
            st.markdown("""
            **Syntax:** `STA address`
            - Stores ACC value to memory
            - Example: `STA 5` → RAM[5] = ACC
            
            **Addressing:** Direct only
            **Flags:** None affected
            """)
    
    with col_inst2:
        st.markdown("#### Arithmetic Instructions")
        
        with st.expander("ADD - Addition"):
            st.markdown("""
            **Immediate:** `ADD #value`
            - Adds literal to ACC
            - Example: `ADD #5` → ACC = ACC + 5
            
            **Direct:** `ADD address`
            - Adds memory value to ACC
            - Example: `ADD 5` → ACC = ACC + RAM[5]
            
            **Flags:** Sets ZF if result is 0
            """)
        
        with st.expander("SUB - Subtraction"):
            st.markdown("""
            **Immediate:** `SUB #value`
            - Subtracts literal from ACC
            - Example: `SUB #5` → ACC = ACC - 5
            
            **Direct:** `SUB address`
            - Subtracts memory value from ACC
            - Example: `SUB 5` → ACC = ACC - RAM[5]
            
            **Flags:** Sets ZF if result is 0
            """)
    
    col_inst3, col_inst4 = st.columns(2)
    
    with col_inst3:
        st.markdown("#### Control Flow Instructions")
        
        with st.expander("JMP - Unconditional Jump"):
            st.markdown("""
            **Syntax:** `JMP address` or `JMP LABEL`
            - Jumps to specified address
            - Example: `JMP LOOP`
            
            **Effect:** PC = address
            **Flags:** None affected
            """)
        
        with st.expander("JZ - Jump if Zero"):
            st.markdown("""
            **Syntax:** `JZ address` or `JZ LABEL`
            - Jumps only if ZF = 1
            - Example: `JZ DONE`
            
            **Effect:** If ZF=1, PC = address
            **Flags:** None affected
            """)
    
    with col_inst4:
        st.markdown("#### System Instructions")
        
        with st.expander("HLT - Halt"):
            st.markdown("""
            **Syntax:** `HLT`
            - Stops CPU execution
            - No operand needed
            
            **Effect:** CPU halts
            **Flags:** None affected
            """)

# Bottom Section
st.markdown("---")
tab_log, tab_mem = st.tabs(["📜 Execution Log", "💾 Memory View"])

with tab_log:
    if st.session_state.execution_log:
        df = pd.DataFrame(st.session_state.execution_log)
        st.dataframe(df, use_container_width=True, height=200)
    else:
        st.info("No instructions executed yet")

with tab_mem:
    mem_data = []
    for i, val in enumerate(cpu.memory):
        if val != 0:
            mem_data.append({'Address': i, 'Value': val, 'Hex': f'0x{val:02X}'})
    
    if mem_data:
        df_mem = pd.DataFrame(mem_data)
        st.dataframe(df_mem, use_container_width=True, height=200)
    else:
        st.info("Memory is empty")
