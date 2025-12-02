import textwrap

def render_bus_svg(bus_type):
    """
    Renders SVG for Single Bus vs Three Bus organization.
    """
    width = 800
    height = 500
    
    if bus_type == "Single Bus":
        # Single Bus: Collision scenario
        svg = f"""
        <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="background: #1e1e1e; border-radius: 8px;">
            <!-- Title -->
            <text x="400" y="40" text-anchor="middle" fill="#fff" font-size="20" font-weight="bold">Single Bus Organization</text>
            
            <!-- Main Bus (Vertical) -->
            <rect x="380" y="80" width="40" height="350" fill="#444" stroke="#666" stroke-width="2"/>
            <text x="400" y="250" text-anchor="middle" fill="#fff" font-size="14" transform="rotate(-90 400 250)">COMMON BUS</text>
            
            <!-- Registers (Left) -->
            <g transform="translate(100, 100)">
                <rect x="0" y="0" width="100" height="50" fill="#333" stroke="#fff" stroke-width="2"/>
                <text x="50" y="30" text-anchor="middle" fill="#fff">R0</text>
                <!-- Path to Bus -->
                <line x1="100" y1="25" x2="280" y2="25" stroke="#ff0000" stroke-width="4" stroke-dasharray="5,5"/>
                <text x="190" y="20" fill="#ff0000" font-size="12">Attempt 1</text>
            </g>
            
            <g transform="translate(100, 200)">
                <rect x="0" y="0" width="100" height="50" fill="#333" stroke="#fff" stroke-width="2"/>
                <text x="50" y="30" text-anchor="middle" fill="#fff">R1</text>
                <!-- Path to Bus -->
                <line x1="100" y1="25" x2="280" y2="25" stroke="#ff0000" stroke-width="4" stroke-dasharray="5,5"/>
                <text x="190" y="20" fill="#ff0000" font-size="12">Attempt 2</text>
            </g>
            
            <!-- ALU (Right) -->
            <g transform="translate(550, 150)">
                <path d="M 0 0 L 100 20 L 100 80 L 0 100 L 0 60 L 20 50 L 0 40 Z" fill="#333" stroke="#fff" stroke-width="2"/>
                <text x="60" y="55" text-anchor="middle" fill="#fff">ALU</text>
                
                <!-- Inputs from Bus -->
                <line x1="-130" y1="30" x2="0" y2="30" stroke="#ff0000" stroke-width="4"/>
                <line x1="-130" y1="70" x2="0" y2="70" stroke="#ff0000" stroke-width="4"/>
                
                <!-- Collision Indicator -->
                <circle cx="-150" cy="50" r="20" fill="#ff0000" opacity="0.5">
                    <animate attributeName="opacity" values="0.5;1;0.5" dur="1s" repeatCount="indefinite"/>
                </circle>
                <text x="-150" y="55" text-anchor="middle" fill="#fff" font-weight="bold">!</text>
            </g>
            
            <text x="400" y="450" text-anchor="middle" fill="#ff4444" font-size="16">COLLISION: Cannot move R0 and R1 to ALU simultaneously!</text>
        </svg>
        """
    else:
        # Three Bus: Parallel flow
        svg = f"""
        <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="background: #1e1e1e; border-radius: 8px;">
            <!-- Title -->
            <text x="400" y="40" text-anchor="middle" fill="#fff" font-size="20" font-weight="bold">Three Bus Organization</text>
            
            <!-- Bus A (Vertical Left) -->
            <rect x="250" y="80" width="20" height="300" fill="#222" stroke="#00ff00" stroke-width="2"/>
            <text x="260" y="390" text-anchor="middle" fill="#00ff00" font-size="12">BUS A</text>
            
            <!-- Bus B (Vertical Right) -->
            <rect x="530" y="80" width="20" height="300" fill="#222" stroke="#00ff00" stroke-width="2"/>
            <text x="540" y="390" text-anchor="middle" fill="#00ff00" font-size="12">BUS B</text>
            
            <!-- Bus C (Bottom Horizontal) -->
            <rect x="100" y="420" width="600" height="20" fill="#222" stroke="#00aaff" stroke-width="2"/>
            <text x="400" y="435" text-anchor="middle" fill="#00aaff" font-size="12">BUS C (Result)</text>
            
            <!-- Registers (Center) -->
            <g transform="translate(350, 100)">
                <rect x="0" y="0" width="100" height="50" fill="#333" stroke="#fff" stroke-width="2"/>
                <text x="50" y="30" text-anchor="middle" fill="#fff">R0</text>
                <!-- To Bus A -->
                <line x1="0" y1="25" x2="-80" y2="25" stroke="#00ff00" stroke-width="3" marker-end="url(#arrow)"/>
            </g>
            
            <g transform="translate(350, 200)">
                <rect x="0" y="0" width="100" height="50" fill="#333" stroke="#fff" stroke-width="2"/>
                <text x="50" y="30" text-anchor="middle" fill="#fff">R1</text>
                <!-- To Bus B -->
                <line x1="100" y1="25" x2="180" y2="25" stroke="#00ff00" stroke-width="3" marker-end="url(#arrow)"/>
            </g>
            
            <!-- ALU (Bottom Center) -->
            <g transform="translate(350, 320)">
                <path d="M 0 0 L 100 0 L 80 60 L 20 60 Z" fill="#333" stroke="#fff" stroke-width="2"/>
                <text x="50" y="30" text-anchor="middle" fill="#fff">ALU</text>
                
                <!-- Inputs -->
                <line x1="-80" y1="10" x2="10" y2="10" stroke="#00ff00" stroke-width="3"/> <!-- From Bus A -->
                <line x1="180" y1="10" x2="90" y2="10" stroke="#00ff00" stroke-width="3"/> <!-- From Bus B -->
                
                <!-- Output to Bus C -->
                <line x1="50" y1="60" x2="50" y2="100" stroke="#00aaff" stroke-width="3" marker-end="url(#arrow)"/>
            </g>
            
            <defs>
                <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                    <path d="M0,0 L0,6 L9,3 z" fill="#00ff00" />
                </marker>
            </defs>
            
            <text x="400" y="470" text-anchor="middle" fill="#00ff00" font-size="16">PARALLEL: R0 -> Bus A and R1 -> Bus B in ONE cycle!</text>
        </svg>
        """
    return textwrap.dedent(svg).strip()

def render_control_svg(instruction, control_type):
    """
    Renders SVG for Hardwired vs Micro-programmed Control Unit.
    """
    width = 800
    height = 500
    
    if control_type == "Hardwired":
        # Hardwired: Logic Gates
        active_color = "#00ff00"
        inactive_color = "#444"
        
        # Determine active path based on instruction
        add_active = instruction == "ADD"
        load_active = instruction == "LOAD"
        store_active = instruction == "STORE"
        mul_active = instruction == "MUL"
        div_active = instruction == "DIV"
        jmp_active = instruction == "JMP"
        cmp_active = instruction == "CMP"
        and_active = instruction == "AND"
        or_active = instruction == "OR"
        
        svg = f"""
        <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="background: #1e1e1e; border-radius: 8px;">
            <text x="400" y="40" text-anchor="middle" fill="#fff" font-size="20" font-weight="bold">Hardwired Control Unit</text>
            
            <!-- Instruction Decoder -->
            <rect x="50" y="100" width="100" height="300" fill="#333" stroke="#fff" stroke-width="2"/>
            <text x="100" y="250" text-anchor="middle" fill="#fff" transform="rotate(-90 100 250)">OPCODE DECODER</text>
            
            <!-- Lines out (showing active instruction) -->
            <line x1="150" y1="150" x2="300" y2="150" stroke="{active_color if add_active else inactive_color}" stroke-width="3">
                {f'<animate attributeName="stroke-dashoffset" from="10" to="0" dur="1s" repeatCount="indefinite"/>' if add_active else ''}
            </line>
            <text x="170" y="140" fill="{active_color if add_active else inactive_color}" font-size="12">ADD/MUL/DIV</text>
            
            <line x1="150" y1="250" x2="300" y2="250" stroke="{active_color if load_active else inactive_color}" stroke-width="3">
                {f'<animate attributeName="stroke-dashoffset" from="10" to="0" dur="1s" repeatCount="indefinite"/>' if load_active else ''}
            </line>
            <text x="170" y="240" fill="{active_color if load_active else inactive_color}" font-size="12">LOAD_Signal</text>
            
            <line x1="150" y1="350" x2="300" y2="350" stroke="{active_color if store_active else inactive_color}" stroke-width="3">
                {f'<animate attributeName="stroke-dashoffset" from="10" to="0" dur="1s" repeatCount="indefinite"/>' if store_active else ''}
            </line>
            <text x="170" y="340" fill="{active_color if store_active else inactive_color}" font-size="12">STORE_Signal</text>
            
            <!-- Logic Gates (Simplified Representation) -->
            <circle cx="350" cy="150" r="20" fill="#222" stroke="{active_color if add_active or mul_active or div_active else inactive_color}" stroke-width="2">
                {f'<animate attributeName="r" values="20;25;20" dur="1s" repeatCount="indefinite"/>' if add_active or mul_active or div_active else ''}
            </circle>
            <text x="350" y="155" text-anchor="middle" fill="#fff" font-size="10">AND</text>
            
            <circle cx="350" cy="250" r="20" fill="#222" stroke="{active_color if load_active else inactive_color}" stroke-width="2"/>
            <text x="350" y="255" text-anchor="middle" fill="#fff" font-size="10">AND</text>
            
            <circle cx="350" cy="350" r="20" fill="#222" stroke="{active_color if store_active else inactive_color}" stroke-width="2"/>
            <text x="350" y="355" text-anchor="middle" fill="#fff" font-size="10">AND</text>
            
            <!-- Control Signals Out -->
            <line x1="370" y1="150" x2="600" y2="150" stroke="{active_color if add_active or mul_active or div_active else inactive_color}" stroke-width="3" marker-end="url(#arrow)"/>
            <text x="610" y="155" fill="#fff">ALU_ENABLE</text>
            
            <line x1="370" y1="250" x2="600" y2="250" stroke="{active_color if load_active else inactive_color}" stroke-width="3" marker-end="url(#arrow)"/>
            <text x="610" y="255" fill="#fff">MEM_READ</text>
            
            <line x1="370" y1="350" x2="600" y2="350" stroke="{active_color if store_active else inactive_color}" stroke-width="3" marker-end="url(#arrow)"/>
            <text x="610" y="355" fill="#fff">MEM_WRITE</text>
            
            <defs>
                <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                    <path d="M0,0 L0,6 L9,3 z" fill="{active_color}" />
                </marker>
            </defs>
        </svg>
        """
    else:
        # Micro-programmed: ROM Table
        row_height = 40
        start_y = 150
        
        # Highlight logic
        instructions_map = {
            "ADD": "#00ff00", "LOAD": "#00ff00", "STORE": "#00ff00",
            "MUL": "#00ff00", "DIV": "#00ff00", "JMP": "#00ff00",
            "CMP": "#00ff00", "AND": "#00ff00", "OR": "#00ff00"
        }
        highlight_color = instructions_map.get(instruction, "#333")
        
        svg = f"""
        <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="background: #1e1e1e; border-radius: 8px;">
            <text x="400" y="40" text-anchor="middle" fill="#fff" font-size="20" font-weight="bold">Micro-programmed Control (Control Store)</text>
            
            <!-- Control Address Register -->
            <rect x="50" y="200" width="100" height="50" fill="#333" stroke="#fff" stroke-width="2"/>
            <text x="100" y="230" text-anchor="middle" fill="#fff">CAR</text>
            <line x1="150" y1="225" x2="250" y2="225" stroke="#fff" stroke-width="2" marker-end="url(#arrow)">
                <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
            </line>
            
            <!-- Control Memory (ROM) -->
            <g transform="translate(250, 100)">
                <rect x="0" y="0" width="400" height="300" fill="#222" stroke="#fff" stroke-width="2"/>
                <text x="200" y="30" text-anchor="middle" fill="#aaa">CONTROL MEMORY (ROM)</text>
                
                <!-- Header -->
                <text x="50" y="60" fill="#fff" font-size="12">Addr</text>
                <text x="150" y="60" fill="#fff" font-size="12">Micro-Instruction (Control Bits)</text>
                
                <!-- Rows with highlights for selected instruction -->
                <rect x="10" y="70" width="380" height="30" fill="{highlight_color if instruction in ['ADD'] else '#333'}" opacity="0.3">
                    {f'<animate attributeName="opacity" values="0.3;0.7;0.3" dur="2s" repeatCount="indefinite"/>' if instruction == 'ADD' else ''}
                </rect>
                <text x="50" y="90" fill="#fff">ADD</text>
                <text x="150" y="90" fill="#fff" font-family="monospace">1 0 0 0 1 0</text>
                
                <rect x="10" y="105" width="380" height="30" fill="{highlight_color if instruction in ['LOAD'] else '#333'}" opacity="0.3">
                    {f'<animate attributeName="opacity" values="0.3;0.7;0.3" dur="2s" repeatCount="indefinite"/>' if instruction == 'LOAD' else ''}
                </rect>
                <text x="50" y="125" fill="#fff">LOAD</text>
                <text x="150" y="125" fill="#fff" font-family="monospace">0 1 0 1 0 0</text>
                
                <rect x="10" y="140" width="380" height="30" fill="{highlight_color if instruction in ['STORE'] else '#333'}" opacity="0.3">
                    {f'<animate attributeName="opacity" values="0.3;0.7;0.3" dur="2s" repeatCount="indefinite"/>' if instruction == 'STORE' else ''}
                </rect>
                <text x="50" y="160" fill="#fff">STORE</text>
                <text x="150" y="160" fill="#fff" font-family="monospace">0 0 1 0 0 1</text>
                
                <text x="200" y="200" fill="#888" font-size="10">... {instruction} row highlighted ...</text>
            </g>
            
            <defs>
                <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                    <path d="M0,0 L0,6 L9,3 z" fill="#fff" />
                </marker>
            </defs>
        </svg>
        """
    return textwrap.dedent(svg).strip()

def render_pipeline_svg(scenario, cycle):
    """
    Renders Space-Time Diagram for Pipeline Hazards with wider grid for scrolling.
    """
    width = 1200  # Wider for scrolling
    height = 400
    cell_w = 60
    cell_h = 40
    start_x = 100
    start_y = 50
    
    # Define instructions and their timing based on scenario
    instructions = []
    
    if scenario == "Non-Pipelined":
        instructions = [
            ("I1: ADD", 0, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I2: SUB", 5, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I3: MUL", 10, ["IF", "ID", "EX", "MEM", "WB"]),
        ]
    elif scenario == "Ideal Case":
        instructions = [
            ("I1: ADD", 0, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I2: SUB", 1, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I3: MUL", 2, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I4: DIV", 3, ["IF", "ID", "EX", "MEM", "WB"]),
        ]
    elif scenario == "Data Hazard":
        instructions = [
            ("I1: ADD R1, R2", 0, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I2: SUB R3, R1", 1, ["IF", "ID", "STALL", "STALL", "EX", "MEM", "WB"]),
            ("I3: OR R4, R5",  3, ["IF", "STALL", "ID", "EX", "MEM", "WB"]),
        ]
    elif scenario == "Control Hazard":
        instructions = [
            ("I1: BEQ Label", 0, ["IF", "ID", "EX", "MEM", "WB"]),
            ("I2: ADD (Flush)", 1, ["IF", "ID", "FLUSH", "-", "-"]),
            ("I3: SUB (Flush)", 2, ["IF", "FLUSH", "-", "-", "-"]),
            ("I4: Target Instr", 3, ["IF", "ID", "EX", "MEM", "WB"]),
        ]

    svg_content = ""
    
    # Draw Grid Headers (Cycles) - More cycles for scrolling
    for i in range(20):
        svg_content += f'<text x="{start_x + i*cell_w + cell_w/2}" y="{start_y - 10}" text-anchor="middle" fill="#888" font-size="12">C{i+1}</text>'
        
    # Draw Instructions
    for row_idx, (name, start_cycle, stages) in enumerate(instructions):
        y = start_y + row_idx * cell_h
        svg_content += f'<text x="10" y="{y + 25}" fill="#fff" font-size="12" font-weight="bold">{name}</text>'
        
        # Draw Stages up to current cycle
        for stage_idx, stage in enumerate(stages):
            current_cycle_for_stage = start_cycle + stage_idx
            
            if current_cycle_for_stage <= cycle:
                x = start_x + current_cycle_for_stage * cell_w
                
                # Color coding
                fill = "#333"
                text_col = "#fff"
                if stage == "STALL":
                    fill = "#ff0000"
                    text_col = "#fff"
                elif stage == "FLUSH":
                    fill = "#666"
                    text_col = "#aaa"
                elif stage == "-":
                    continue
                else:
                    fill = "#00aa00"
                
                svg_content += f"""
                <rect x="{x}" y="{y}" width="{cell_w-2}" height="{cell_h-2}" fill="{fill}" rx="4" opacity="1">
                    <animate attributeName="opacity" values="0;1" dur="0.5s" fill="freeze"/>
                </rect>
                <text x="{x + cell_w/2}" y="{y + 25}" text-anchor="middle" fill="{text_col}" font-size="12">{stage}</text>
                """

    svg = f"""
    <div style="width: 100%; overflow-x: auto; background: #1e1e1e; border-radius: 8px;">
        <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">
            {svg_content}
        </svg>
    </div>
    """
    return textwrap.dedent(svg).strip()

def render_instruction_format_svg(format_type, expression="A = B + C"):
    """
    Renders SVG for different Instruction Formats (0, 1, 2, 3 Address).
    """
    width = 800
    height = 450
    
    # Common styles
    reg_style = 'fill="#333" stroke="#fff" stroke-width="2"'
    mem_style = 'fill="#222" stroke="#888" stroke-width="1"'
    active_path = 'stroke="#00ff00" stroke-width="3" marker-end="url(#arrow)" stroke-dasharray="5,5"'
    text_style = 'fill="#fff" text-anchor="middle"'
    
    content = ""
    explanation = ""
    
    if format_type == "3-Address":
        content = f"""
        <!-- Instruction -->
        <rect x="250" y="50" width="300" height="50" {reg_style}/>
        <line x1="325" y1="50" x2="325" y2="100" stroke="#fff"/>
        <line x1="400" y1="50" x2="400" y2="100" stroke="#fff"/>
        <line x1="475" y1="50" x2="475" y2="100" stroke="#fff"/>
        <text x="287" y="80" {text_style}>OPCODE</text>
        <text x="362" y="80" {text_style}>Dest(R1)</text>
        <text x="437" y="80" {text_style}>Src1(R2)</text>
        <text x="512" y="80" {text_style}>Src2(R3)</text>
        
        <!-- Registers -->
        <g transform="translate(150, 200)">
            <rect x="0" y="0" width="80" height="40" {reg_style}/> <text x="40" y="25" {text_style}>R1</text>
            <rect x="200" y="0" width="80" height="40" {reg_style}/> <text x="240" y="25" {text_style}>R2</text>
            <rect x="400" y="0" width="80" height="40" {reg_style}/> <text x="440" y="25" {text_style}>R3</text>
        </g>
        
        <!-- ALU Operation -->
        <path d="M 350 300 L 450 300 L 430 360 L 370 360 Z" {reg_style}/>
        <text x="400" y="340" {text_style}>ALU (+)</text>
        
        <!-- Animated Paths -->
        <path d="M 390 240 L 390 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 590 240 L 590 270 L 410 270 L 410 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 400 360 L 400 390 L 190 390 L 190 240" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        """
        explanation = "Operation: R1 ← R2 + R3. Explicitly specifies Destination and two Sources."

    elif format_type == "2-Address":
        content = f"""
        <!-- Instruction -->
        <rect x="300" y="50" width="200" height="50" {reg_style}/>
        <line x1="366" y1="50" x2="366" y2="100" stroke="#fff"/>
        <line x1="433" y1="50" x2="433" y2="100" stroke="#fff"/>
        <text x="333" y="80" {text_style}>OP</text>
        <text x="400" y="80" {text_style}>Dest/Src1</text>
        <text x="466" y="80" {text_style}>Src2</text>
        
        <!-- Registers -->
        <g transform="translate(200, 200)">
            <rect x="0" y="0" width="80" height="40" {reg_style}/> <text x="40" y="25" {text_style}>R1</text>
            <rect x="300" y="0" width="80" height="40" {reg_style}/> <text x="340" y="25" {text_style}>R2</text>
        </g>
        
        <!-- ALU -->
        <path d="M 350 300 L 450 300 L 430 360 L 370 360 Z" {reg_style}/>
        <text x="400" y="340" {text_style}>ALU</text>
        
        <!-- Animated Paths -->
        <path d="M 240 240 L 240 280 L 380 280 L 380 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 540 240 L 540 280 L 420 280 L 420 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 400 360 L 400 390 L 220 390 L 220 240" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        """
        explanation = "Operation: R1 ← R1 + R2. Destination is also one of the Sources (Overwritten)."

    elif format_type == "1-Address":
        content = f"""
        <!-- Instruction -->
        <rect x="300" y="50" width="200" height="50" {reg_style}/>
        <line x1="400" y1="50" x2="400" y2="100" stroke="#fff"/>
        <text x="350" y="80" {text_style}>OPCODE</text>
        <text x="450" y="80" {text_style}>Addr (X)</text>
        
        <!-- Components -->
        <rect x="200" y="200" width="80" height="40" {reg_style}/> <text x="240" y="225" {text_style}>ACC</text>
        <rect x="500" y="180" width="100" height="80" {mem_style}/> <text x="550" y="225" {text_style}>RAM[X]</text>
        
        <!-- ALU -->
        <path d="M 350 300 L 450 300 L 430 360 L 370 360 Z" {reg_style}/>
        <text x="400" y="340" {text_style}>ALU</text>
        
        <!-- Animated Paths -->
        <path d="M 240 240 L 240 280 L 380 280 L 380 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 550 260 L 550 280 L 420 280 L 420 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 400 360 L 400 390 L 220 390 L 220 240" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        """
        explanation = "Operation: ACC ← ACC + M[X]. Uses an implicit Accumulator register."

    elif format_type == "0-Address":
        content = f"""
        <!-- Instruction -->
        <rect x="350" y="50" width="100" height="50" {reg_style}/>
        <text x="400" y="80" {text_style}>OP (ADD)</text>
        
        <!-- Stack -->
        <g transform="translate(350, 150)">
            <rect x="0" y="0" width="100" height="150" fill="none" stroke="#fff" stroke-width="2"/>
            <line x1="0" y1="150" x2="100" y2="150" stroke="#fff" stroke-width="2"/>
            
            <!-- Stack Items -->
            <rect x="10" y="110" width="80" height="30" fill="#444" stroke="#666"/> <text x="50" y="130" {text_style}>A</text>
            <rect x="10" y="70" width="80" height="30" fill="#444" stroke="#666"/> <text x="50" y="90" {text_style}>B</text>
            <text x="120" y="85" fill="#0f0" font-size="12">TOS</text>
        </g>
        
        <!-- ALU -->
        <path d="M 550 200 L 650 200 L 630 260 L 570 260 Z" {reg_style}/>
        <text x="600" y="240" {text_style}>ALU</text>
        
        <!-- Animated Paths -->
        <path d="M 460 85 L 500 85 L 500 180 L 580 180 L 580 200" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 460 125 L 520 125 L 520 180 L 620 180 L 620 200" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        <path d="M 600 260 L 600 320 L 400 320 L 400 300" {active_path}>
            <animate attributeName="stroke-dashoffset" from="10" to="0" dur="2s" repeatCount="indefinite"/>
        </path>
        """
        explanation = "Operation: Pop A, Pop B, Add, Push Result. Uses a Stack (LIFO)."

    svg = f"""
    <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="background: #1e1e1e; border-radius: 8px;">
        <defs>
            <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <path d="M0,0 L0,6 L9,3 z" fill="#00ff00" />
            </marker>
        </defs>
        <text x="{width/2}" y="30" {text_style} font-size="18" font-weight="bold">{format_type} Format</text>
        {content}
        <text x="{width/2}" y="{height-20}" {text_style} fill="#aaa" font-size="14">{explanation}</text>
    </svg>
    """
    return textwrap.dedent(svg).strip()

def render_addressing_mode_svg(mode):
    """
    Renders SVG for Addressing Modes with CSS animations.
    """
    width = 800
    height = 500
    
    # Styles
    box_style = 'fill="#333" stroke="#fff" stroke-width="2"'
    mem_box = 'fill="#222" stroke="#666" stroke-width="1"'
    text_style = 'fill="#fff" text-anchor="middle"'
    
    # CSS Animation Class
    path_class = 'class="flow"'
    
    content = ""
    ea_formula = ""
    
    # Instruction Block (Common)
    instr_svg = f"""
    <g transform="translate(50, 50)">
        <rect x="0" y="0" width="200" height="60" {box_style}/>
        <line x1="80" y1="0" x2="80" y2="60" stroke="#fff"/>
        <text x="40" y="35" {text_style}>OPCODE</text>
        <text x="140" y="35" {text_style}>Address (A)</text>
    </g>
    """
    
    if mode == "Immediate":
        content = f"""
        {instr_svg}
        <path d="M 140 80 L 140 150" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        <rect x="90" y="150" width="100" height="50" {box_style} fill="#444"/>
        <text x="140" y="180" {text_style}>Operand</text>
        <text x="350" y="100" fill="#aaa" font-size="14">Operand is part of instruction.</text>
        """
        ea_formula = "EA = None (Operand = A)"

    elif mode == "Direct":
        content = f"""
        {instr_svg}
        <g transform="translate(400, 50)">
            <rect x="0" y="0" width="150" height="300" {mem_box}/>
            <text x="75" y="20" {text_style}>MEMORY</text>
            <rect x="10" y="100" width="130" height="40" fill="#444" stroke="#0f0" stroke-width="2"/>
            <text x="75" y="125" {text_style}>Operand</text>
            <text x="-30" y="125" fill="#fff">Addr A</text>
        </g>
        <path d="M 150 110 L 150 170 L 390 170" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        """
        ea_formula = "EA = A"

    elif mode == "Indirect":
        content = f"""
        {instr_svg}
        <g transform="translate(400, 50)">
            <rect x="0" y="0" width="150" height="350" {mem_box}/>
            <text x="75" y="20" {text_style}>MEMORY</text>
            <rect x="10" y="80" width="130" height="40" fill="#444" stroke="#0f0"/>
            <text x="75" y="105" {text_style}>Pointer (P)</text>
            <text x="-30" y="105" fill="#fff">Addr A</text>
            <rect x="10" y="250" width="130" height="40" fill="#444" stroke="#0f0"/>
            <text x="75" y="275" {text_style}>Operand</text>
            <text x="-30" y="275" fill="#fff">Addr P</text>
        </g>
        <path d="M 150 110 L 150 150 L 390 150" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        <path d="M 480 120 L 520 120 L 520 200 L 420 200 L 420 240" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        """
        ea_formula = "EA = Memory[A]"
    
    elif mode == "Register Direct":
        content = f"""
        {instr_svg}
        <g transform="translate(350, 150)">
            <rect x="0" y="0" width="200" height="200" {mem_box}/>
            <text x="100" y="30" {text_style}>REGISTER FILE</text>
            <rect x="20" y="50" width="160" height="30" fill="#444" stroke="#666"/> <text x="100" y="70" {text_style}>R0</text>
            <rect x="20" y="90" width="160" height="30" fill="#444" stroke="#0f0" stroke-width="2" class="pulse"/> <text x="100" y="110" {text_style}>R[A] (Selected)</text>
            <rect x="20" y="130" width="160" height="30" fill="#444" stroke="#666"/> <text x="100" y="150" {text_style}>R2</text>
            <rect x="20" y="170" width="160" height="30" fill="#444" stroke="#666"/> <text x="100" y="190" {text_style}>R3</text>
        </g>
        <path d="M 150 80 L 300 80 L 300 150 L 350 150" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        """
        ea_formula = "EA = Register[A]"

    elif mode == "Relative":
        content = f"""
        {instr_svg}
        <g transform="translate(50, 200)">
            <rect x="0" y="0" width="100" height="50" {box_style}/>
            <text x="50" y="30" {text_style}>PC</text>
        </g>
        <circle cx="250" cy="150" r="30" fill="#333" stroke="#fff" class="pulse"/>
        <text x="250" y="155" {text_style} font-size="20">+</text>
        <g transform="translate(450, 50)">
            <rect x="0" y="0" width="150" height="300" {mem_box}/>
            <text x="75" y="20" {text_style}>MEMORY</text>
            <rect x="10" y="150" width="130" height="40" fill="#444" stroke="#0f0"/>
            <text x="75" y="175" {text_style}>Operand</text>
            <text x="150" y="175" fill="#fff">Addr (PC+A)</text>
        </g>
        <path d="M 150 80 L 220 130" {path_class} stroke="#00ff00" stroke-width="3" fill="none"/>
        <path d="M 100 200 L 220 170" {path_class} stroke="#00ff00" stroke-width="3" fill="none"/>
        <path d="M 280 150 L 440 220" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        """
        ea_formula = "EA = PC + A"

    elif mode == "Indexed":
        content = f"""
        {instr_svg}
        <g transform="translate(50, 200)">
            <rect x="0" y="0" width="100" height="50" {box_style}/>
            <text x="50" y="30" {text_style}>Index Reg (XR)</text>
        </g>
        <circle cx="250" cy="150" r="30" fill="#333" stroke="#fff" class="pulse"/>
        <text x="250" y="155" {text_style} font-size="20">+</text>
        <g transform="translate(450, 50)">
            <rect x="0" y="0" width="150" height="300" {mem_box}/>
            <text x="75" y="20" {text_style}>MEMORY</text>
            <rect x="10" y="150" width="130" height="40" fill="#444" stroke="#0f0"/>
            <text x="75" y="175" {text_style}>Operand</text>
            <text x="150" y="175" fill="#fff">Addr (A+XR)</text>
        </g>
        <path d="M 150 80 L 220 130" {path_class} stroke="#00ff00" stroke-width="3" fill="none"/>
        <path d="M 100 200 L 220 170" {path_class} stroke="#00ff00" stroke-width="3" fill="none"/>
        <path d="M 280 150 L 440 220" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        """
        ea_formula = "EA = A + XR"
    
    elif mode == "Base+Offset":
        content = f"""
        {instr_svg}
        <text x="180" y="90" fill="#aaa" font-size="12">Offset</text>
        <g transform="translate(50, 200)">
            <rect x="0" y="0" width="100" height="50" {box_style}/>
            <text x="50" y="30" {text_style}>Base Reg</text>
        </g>
        <circle cx="250" cy="150" r="30" fill="#333" stroke="#fff" class="pulse"/>
        <text x="250" y="155" {text_style} font-size="20">+</text>
        <g transform="translate(450, 50)">
            <rect x="0" y="0" width="150" height="300" {mem_box}/>
            <text x="75" y="20" {text_style}>MEMORY</text>
            <rect x="10" y="150" width="130" height="40" fill="#444" stroke="#0f0"/>
            <text x="75" y="175" {text_style}>Operand</text>
            <text x="150" y="175" fill="#fff">Addr (Base+Offset)</text>
        </g>
        <path d="M 150 80 L 220 130" {path_class} stroke="#00ff00" stroke-width="3" fill="none"/>
        <path d="M 100 200 L 220 170" {path_class} stroke="#00ff00" stroke-width="3" fill="none"/>
        <path d="M 280 150 L 440 220" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        """
        ea_formula = "EA = Base + Offset"
    
    elif mode == "Auto-increment":
        content = f"""
        {instr_svg}
        <g transform="translate(50, 150)">
            <rect x="0" y="0" width="100" height="50" {box_style}/>
            <text x="50" y="30" {text_style}>Ptr Reg</text>
            <rect x="110" y="10" width="40" height="30" fill="#f90" stroke="#fff" class="pulse"/>
            <text x="130" y="30" {text_style} font-size="16">++</text>
        </g>
        <g transform="translate(400, 50)">
            <rect x="0" y="0" width="200" height="350" {mem_box}/>
            <text x="100" y="30" {text_style}>MEMORY</text>
            <rect x="20" y="80" width="160" height="30" fill="#444" stroke="#0f0"/> 
            <text x="100" y="100" {text_style}>Data[i]</text>
            <text x="20" y="100" fill="#0f0">→</text>
            <rect x="20" y="120" width="160" height="30" fill="#333" stroke="#666"/> 
            <text x="100" y="140" {text_style} fill="#888">Data[i+1]</text>
            <rect x="20" y="160" width="160" height="30" fill="#333" stroke="#666"/> 
            <text x="100" y="180" {text_style} fill="#888">Data[i+2]</text>
        </g>
        <path d="M 150 175 L 390 175" {path_class} stroke="#00ff00" stroke-width="3" fill="none" marker-end="url(#arrow)"/>
        <!-- Update Path -->
        <path d="M 150 150 Q 150 120 100 150" stroke="#f90" stroke-width="2" fill="none" marker-end="url(#arrow)"/>
        <text x="150" y="130" fill="#f90" font-size="10">Update</text>
        """
        ea_formula = "EA = Ptr++  (Post-increment)"

    svg = f"""
    <svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" style="background: #1e1e1e; border-radius: 8px;">
        <defs>
            <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <path d="M0,0 L0,6 L9,3 z" fill="#00ff00" />
            </marker>
            <style>
                @keyframes dash {{
                    to {{ stroke-dashoffset: -20; }}
                }}
                .flow {{
                    stroke-dasharray: 10, 10;
                    animation: dash 1s linear infinite;
                }}
                @keyframes pulse {{
                    0% {{ opacity: 0.5; }}
                    50% {{ opacity: 1; }}
                    100% {{ opacity: 0.5; }}
                }}
                .pulse {{
                    animation: pulse 2s ease-in-out infinite;
                }}
            </style>
        </defs>
        <text x="{width/2}" y="30" {text_style} font-size="18" font-weight="bold">{mode} Addressing</text>
        <text x="{width/2}" y="{height-30}" {text_style} fill="#0f0" font-size="16" font-family="monospace">{ea_formula}</text>
        {content}
    </svg>
    """
    return textwrap.dedent(svg).strip()
