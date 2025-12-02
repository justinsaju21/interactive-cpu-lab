# Interactive CPU Lab

A Streamlit-based interactive laboratory for visualizing Computer Architecture concepts.

## Features

### 1. Pipeline Hazards Visualization
- **Interactive Space-Time Diagram**: Scrollable 20-cycle visualization of instruction execution.
- **Hazard Simulation**: Visualizes Structural, Data, and Control hazards with stalls and flushes.
- **Controls**: Play, Pause, Step Forward/Back, and Speed control.
- **Metrics**: Calculates CPI, Throughput, and Speedup.

### 2. Control Unit Design
- **Visualizations**: Hardwired (Logic Gates) vs. Micro-programmed (ROM) control units.
- **Instruction Support**: Detailed signal generation for ADD, LOAD, STORE, MUL, DIV, JMP, CMP, AND, OR.
- **Signal Analysis**: Real-time display of active control signals.

### 3. Addressing Modes
- **Animated Data Paths**: Visualizes data flow for 8 different addressing modes.
- **Modes Supported**:
  - Immediate
  - Direct
  - Indirect
  - Register Direct
  - Relative
  - Indexed
  - Base + Offset
  - Auto-increment
- **Educational Info**: Pros, cons, and use cases for each mode.

### 4. Instruction Formats
- **Visual Breakdown**: 3-Address, 2-Address, 1-Address, and 0-Address (Stack) formats.
- **Code Density Analysis**: Compare instruction counts for high-level expressions.

### 5. Bus Organization
- **Architecture Comparison**: Single Bus vs. Three Bus organization.
- **Performance Metrics**: Hardware cost vs. execution speed trade-offs.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/justinsaju21/interactive-cpu-lab.git
   ```
2. Install dependencies:
   ```bash
   pip install streamlit pandas
   ```
3. Run the application:
   ```bash
   streamlit run Home.py
   ```

## Technologies Used
- **Python**: Core logic.
- **Streamlit**: Web interface and interactivity.
- **SVG**: Custom dynamic visualizations (generated in Python).
- **CSS**: Custom styling and animations.

## License
MIT
