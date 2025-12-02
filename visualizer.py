def render_cpu_svg(cpu, active_state, highlight_mode="normal"):
    """
    Render CPU schematic with different highlighting modes for teaching.
    
    highlight_mode:
    - "normal": Standard execution highlighting
    - "pipeline": Highlight current pipeline stage
    - "addressing": Emphasize addressing mode differences
    """
    
    active_paths = active_state.get('paths', [])
    active_components = active_state.get('components', [])
    mode = active_state.get('mode', 'direct')
    stage_name = active_state.get('stage_name', '')
    
    # Helper functions
    def is_active_path(name):
        return name in active_paths
    
    def is_active_component(name):
        return name in active_components
    
    def get_path_color(name):
        if not is_active_path(name):
            return "#444444"
        
        # Special coloring for addressing mode teaching
        if highlight_mode == "addressing":
            if mode == 'immediate' and 'IR' in name:
                return "#ff00ff"  # Magenta for immediate
            elif mode == 'direct' and 'RAM' in name:
                return "#00ffff"  # Cyan for direct
        
        return "#00ff00"  # Default green
    
    def get_path_width(name):
        return "4" if is_active_path(name) else "2"
    
    def get_comp_fill(name):
        if not is_active_component(name):
            return "#222222"
        
        # Pipeline stage coloring
        if highlight_mode == "pipeline":
            if stage_name == "FETCH" and name in ['PC', 'RAM', 'IR']:
                return "#3b82f6"  # Blue for fetch
            elif stage_name == "DECODE" and name in ['IR', 'CU']:
                return "#f59e0b"  # Orange for decode
            elif stage_name == "EXECUTE":
                return "#10b981"  # Green for execute
        
        # Addressing mode coloring
        if highlight_mode == "addressing":
            if mode == 'immediate' and name == 'IR':
                return "#ff00ff"  # Magenta source
            elif mode == 'direct' and name == 'RAM':
                return "#00ffff"  # Cyan source
            elif name == 'ACC':
                return "#fbbf24"  # Yellow destination
        
        return "#ffaa00"  # Default orange
    
    def get_comp_stroke(name):
        if is_active_component(name):
            return "#ffff00"
        return "#444444"
    
    def get_comp_stroke_width(name):
        return "3" if is_active_component(name) else "2"
    
    # Stage indicator for pipeline mode
    stage_indicator = ""
    if highlight_mode == "pipeline":
        stage_colors = {"FETCH": "#3b82f6", "DECODE": "#f59e0b", "EXECUTE": "#10b981"}
        stage_color = stage_colors.get(stage_name, "#666")
        stage_indicator = f"""
        <rect x="10" y="10" width="200" height="40" fill="{stage_color}" rx="5"/>
        <text x="110" y="35" text-anchor="middle" fill="#fff" font-size="16" font-weight="bold">
            STAGE: {stage_name}
        </text>
        """
    
    # Addressing mode indicator
    addressing_indicator = ""
    if highlight_mode == "addressing" and mode:
        mode_color = "#ff00ff" if mode == 'immediate' else "#00ffff"
        mode_text = "IMMEDIATE MODE" if mode == 'immediate' else "DIRECT MODE"
        addressing_indicator = f"""
        <rect x="10" y="10" width="220" height="40" fill="{mode_color}" rx="5"/>
        <text x="120" y="35" text-anchor="middle" fill="#000" font-size="14" font-weight="bold">
            {mode_text}
        </text>
        """
    
    svg = f"""
    <svg width="800" height="500" viewBox="0 0 800 500" xmlns="http://www.w3.org/2000/svg" 
         style="background: #1a1a1a; border-radius: 8px; border: 2px solid #333;">
        
        {stage_indicator}
        {addressing_indicator}
        
        <!-- Main Data Bus -->
        <line x1="400" y1="50" x2="400" y2="450" 
              stroke="{get_path_color('BUS_MAIN')}" 
              stroke-width="{get_path_width('BUS_MAIN')}" />
        <text x="410" y="250" fill="#666" font-size="12" transform="rotate(90 410 250)">DATA BUS</text>
        
        <!-- RAM (Left) -->
        <rect x="50" y="150" width="150" height="200" 
              fill="{get_comp_fill('RAM')}" 
              stroke="{get_comp_stroke('RAM')}" 
              stroke-width="{get_comp_stroke_width('RAM')}" rx="5"/>
        <text x="125" y="180" text-anchor="middle" fill="#fff" font-size="14" font-weight="bold">RAM</text>
        <text x="125" y="200" text-anchor="middle" fill="#888" font-size="11">256 Bytes</text>
        
        <!-- RAM to Bus connection -->
        <line x1="200" y1="250" x2="400" y2="250" 
              stroke="{get_path_color('RAM_TO_BUS')}" 
              stroke-width="{get_path_width('RAM_TO_BUS')}" 
              marker-end="url(#arrowhead)"/>
        <line x1="400" y1="260" x2="200" y2="260" 
              stroke="{get_path_color('BUS_TO_RAM')}" 
              stroke-width="{get_path_width('BUS_TO_RAM')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- PC (Top Right) -->
        <rect x="600" y="50" width="150" height="60" 
              fill="{get_comp_fill('PC')}" 
              stroke="{get_comp_stroke('PC')}" 
              stroke-width="{get_comp_stroke_width('PC')}" rx="5"/>
        <text x="625" y="75" fill="#fff" font-size="12">PC</text>
        <text x="720" y="90" text-anchor="middle" fill="#0f0" font-size="20" font-weight="bold">{cpu.pc}</text>
        
        <!-- PC to Bus -->
        <line x1="600" y1="80" x2="400" y2="80" 
              stroke="{get_path_color('PC_TO_BUS')}" 
              stroke-width="{get_path_width('PC_TO_BUS')}" 
              marker-end="url(#arrowhead)"/>
        <line x1="400" y1="90" x2="600" y2="90" 
              stroke="{get_path_color('BUS_TO_PC')}" 
              stroke-width="{get_path_width('BUS_TO_PC')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- IR (Middle Right) -->
        <rect x="600" y="140" width="150" height="60" 
              fill="{get_comp_fill('IR')}" 
              stroke="{get_comp_stroke('IR')}" 
              stroke-width="{get_comp_stroke_width('IR')}" rx="5"/>
        <text x="625" y="165" fill="#fff" font-size="12">IR</text>
        <text x="675" y="185" text-anchor="middle" fill="#0ff" font-size="11" font-family="monospace">{cpu.ir[:15]}</text>
        
        <!-- IR to Bus -->
        <line x1="600" y1="170" x2="400" y2="170" 
              stroke="{get_path_color('IR_TO_BUS')}" 
              stroke-width="{get_path_width('IR_TO_BUS')}" 
              marker-end="url(#arrowhead)"/>
        <line x1="400" y1="180" x2="600" y2="180" 
              stroke="{get_path_color('BUS_TO_IR')}" 
              stroke-width="{get_path_width('BUS_TO_IR')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- IR to CU (for decode stage) -->
        <line x1="675" y1="200" x2="675" y2="410" 
              stroke="{get_path_color('IR_TO_CU')}" 
              stroke-width="{get_path_width('IR_TO_CU')}" 
              stroke-dasharray="5,5"
              marker-end="url(#arrowhead)"/>
        
        <!-- ACC (Lower Right) -->
        <rect x="600" y="230" width="150" height="60" 
              fill="{get_comp_fill('ACC')}" 
              stroke="{get_comp_stroke('ACC')}" 
              stroke-width="{get_comp_stroke_width('ACC')}" rx="5"/>
        <text x="625" y="255" fill="#fff" font-size="12">ACC</text>
        <text x="720" y="275" text-anchor="middle" fill="#0f0" font-size="20" font-weight="bold">{cpu.acc}</text>
        
        <!-- ACC to Bus -->
        <line x1="600" y1="260" x2="400" y2="260" 
              stroke="{get_path_color('ACC_TO_BUS')}" 
              stroke-width="{get_path_width('ACC_TO_BUS')}" 
              marker-end="url(#arrowhead)"/>
        <line x1="400" y1="270" x2="600" y2="270" 
              stroke="{get_path_color('BUS_TO_ACC')}" 
              stroke-width="{get_path_width('BUS_TO_ACC')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- ACC to ALU connection -->
        <line x1="675" y1="290" x2="675" y2="330" 
              stroke="{get_path_color('ACC_TO_ALU')}" 
              stroke-width="{get_path_width('ACC_TO_ALU')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- ALU (Bottom Right) -->
        <path d="M 600 330 L 750 330 L 730 390 L 620 390 Z" 
              fill="{get_comp_fill('ALU')}" 
              stroke="{get_comp_stroke('ALU')}" 
              stroke-width="{get_comp_stroke_width('ALU')}"/>
        <text x="675" y="365" text-anchor="middle" fill="#fff" font-size="14" font-weight="bold">ALU</text>
        
        <!-- Bus to ALU -->
        <line x1="400" y1="360" x2="600" y2="360" 
              stroke="{get_path_color('BUS_TO_ALU')}" 
              stroke-width="{get_path_width('BUS_TO_ALU')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- ALU to ACC -->
        <line x1="675" y1="330" x2="675" y2="290" 
              stroke="{get_path_color('ALU_TO_ACC')}" 
              stroke-width="{get_path_width('ALU_TO_ACC')}" 
              marker-end="url(#arrowhead)"/>
        
        <!-- Control Unit (Bottom Center) -->
        <rect x="250" y="410" width="300" height="60" 
              fill="{get_comp_fill('CU')}" 
              stroke="{get_comp_stroke('CU')}" 
              stroke-width="{get_comp_stroke_width('CU')}" rx="10"/>
        <text x="400" y="445" text-anchor="middle" fill="#fff" font-size="16" font-weight="bold">CONTROL UNIT</text>
        
        <!-- Zero Flag Indicator -->
        <circle cx="50" cy="50" r="20" fill="{'#0f0' if cpu.zf else '#333'}" stroke="#666" stroke-width="2"/>
        <text x="50" y="55" text-anchor="middle" fill="#000" font-size="12" font-weight="bold">ZF</text>
        
        <!-- Arrow marker definition -->
        <defs>
            <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                <polygon points="0 0, 10 3, 0 6" fill="#00ff00"/>
            </marker>
        </defs>
    </svg>
    """
    
    return svg.strip()
