class EducationalCPU:
    def __init__(self):
        self.memory = [0] * 256
        self.pc = 0
        self.acc = 0
        self.ir = "NOP"
        self.zf = False
        self.halted = False
        self.program = []
        self.labels = {}
        
        # Pipeline State for educational visualization
        self.pipeline_stage = 0  # 0=FETCH, 1=DECODE, 2=EXECUTE
        self.fetched_instruction = None
        self.decoded_instruction = None
        
        self.current_instruction = {
            'opcode': 'NOP',
            'operand': 0,
            'mode': 'direct',
            'source': 'NOP'
        }

    def reset(self):
        self.memory = [0] * 256
        self.pc = 0
        self.acc = 0
        self.ir = "NOP"
        self.zf = False
        self.halted = False
        self.pipeline_stage = 0
        self.fetched_instruction = None
        self.decoded_instruction = None
        self.current_instruction = {
            'opcode': 'NOP',
            'operand': 0,
            'mode': 'direct',
            'source': 'NOP'
        }

    def assemble(self, code_text):
        """Parse assembly code with immediate (#) and direct addressing."""
        self.program = []
        self.labels = {}
        lines = code_text.strip().split('\n')
        
        # Pass 1: Find labels
        clean_lines = []
        instruction_count = 0
        
        for line in lines:
            line = line.split(';')[0].strip()
            if not line:
                continue
            
            if ':' in line:
                label, rest = line.split(':', 1)
                self.labels[label.strip().upper()] = instruction_count
                line = rest.strip()
            
            if line:
                clean_lines.append(line)
                instruction_count += 1
        
        # Pass 2: Parse instructions
        for line in clean_lines:
            parts = line.split()
            opcode = parts[0].upper()
            operand_str = parts[1] if len(parts) > 1 else None
            operand = 0
            mode = 'direct'
            
            if operand_str:
                if operand_str.startswith('#'):
                    mode = 'immediate'
                    operand = int(operand_str[1:])
                else:
                    if operand_str.upper() in self.labels:
                        operand = self.labels[operand_str.upper()]
                    else:
                        operand = int(operand_str)
            
            self.program.append({
                'opcode': opcode,
                'operand': operand,
                'mode': mode,
                'source': line
            })

    def step_pipeline(self):
        """Execute one pipeline stage for educational purposes."""
        if self.halted:
            return {
                'stage': 'HALTED',
                'explanation': 'CPU has halted',
                'paths': [],
                'components': [],
                'stage_name': 'HALTED'
            }
        
        active_paths = []
        active_components = []
        explanation = ""
        stage_name = ""
        
        # FETCH Stage
        if self.pipeline_stage == 0:
            stage_name = "FETCH"
            if self.pc < len(self.program):
                self.fetched_instruction = self.program[self.pc]
                self.ir = self.fetched_instruction['source']
                active_paths = ['PC_TO_BUS', 'BUS_TO_RAM', 'RAM_TO_BUS', 'BUS_TO_IR']
                active_components = ['PC', 'RAM', 'IR']
                explanation = f"📥 FETCH: Reading instruction at address {self.pc} from memory into IR"
                self.pc += 1
            else:
                self.halted = True
                return {
                    'stage': 'HALTED',
                    'explanation': 'End of program',
                    'paths': [],
                    'components': [],
                    'stage_name': 'HALTED'
                }
        
        # DECODE Stage
        elif self.pipeline_stage == 1:
            stage_name = "DECODE"
            self.decoded_instruction = self.fetched_instruction
            self.current_instruction = self.decoded_instruction
            active_components = ['IR', 'CU']
            active_paths = ['IR_TO_CU']
            
            opcode = self.decoded_instruction['opcode']
            mode = self.decoded_instruction['mode']
            operand = self.decoded_instruction['operand']
            
            mode_str = "IMMEDIATE" if mode == 'immediate' else "DIRECT"
            explanation = f"🔍 DECODE: Instruction is '{opcode}' with {mode_str} addressing (operand: {operand})"
        
        # EXECUTE Stage
        elif self.pipeline_stage == 2:
            stage_name = "EXECUTE"
            instr = self.current_instruction
            opcode = instr['opcode']
            operand = instr['operand']
            mode = instr['mode']
            
            active_components = ['CU']
            
            if opcode == "LDA":
                if mode == 'immediate':
                    self.acc = operand
                    active_paths = ['IR_TO_BUS', 'BUS_TO_ACC']
                    active_components.extend(['IR', 'ACC'])
                    explanation = f"⚡ EXECUTE: Load immediate value {operand} → ACC"
                else:
                    self.acc = self.memory[operand]
                    active_paths = ['RAM_TO_BUS', 'BUS_TO_ACC']
                    active_components.extend(['RAM', 'ACC'])
                    explanation = f"⚡ EXECUTE: Load from RAM[{operand}]={self.acc} → ACC"
            
            elif opcode == "STA":
                self.memory[operand] = self.acc
                active_paths = ['ACC_TO_BUS', 'BUS_TO_RAM']
                active_components.extend(['ACC', 'RAM'])
                explanation = f"⚡ EXECUTE: Store ACC={self.acc} → RAM[{operand}]"
            
            elif opcode == "ADD":
                if mode == 'immediate':
                    old_acc = self.acc
                    self.acc = (self.acc + operand) % 256
                    active_paths = ['IR_TO_BUS', 'BUS_TO_ALU', 'ACC_TO_ALU', 'ALU_TO_ACC']
                    active_components.extend(['IR', 'ACC', 'ALU'])
                    explanation = f"⚡ EXECUTE: ALU adds {old_acc} + {operand} = {self.acc}"
                else:
                    val = self.memory[operand]
                    old_acc = self.acc
                    self.acc = (self.acc + val) % 256
                    active_paths = ['RAM_TO_BUS', 'BUS_TO_ALU', 'ACC_TO_ALU', 'ALU_TO_ACC']
                    active_components.extend(['RAM', 'ACC', 'ALU'])
                    explanation = f"⚡ EXECUTE: ALU adds {old_acc} + RAM[{operand}]({val}) = {self.acc}"
                self.zf = (self.acc == 0)
            
            elif opcode == "SUB":
                if mode == 'immediate':
                    old_acc = self.acc
                    self.acc = (self.acc - operand) % 256
                    active_paths = ['IR_TO_BUS', 'BUS_TO_ALU', 'ACC_TO_ALU', 'ALU_TO_ACC']
                    active_components.extend(['IR', 'ACC', 'ALU'])
                    explanation = f"⚡ EXECUTE: ALU subtracts {old_acc} - {operand} = {self.acc}"
                else:
                    val = self.memory[operand]
                    old_acc = self.acc
                    self.acc = (self.acc - val) % 256
                    active_paths = ['RAM_TO_BUS', 'BUS_TO_ALU', 'ACC_TO_ALU', 'ALU_TO_ACC']
                    active_components.extend(['RAM', 'ACC', 'ALU'])
                    explanation = f"⚡ EXECUTE: ALU subtracts {old_acc} - RAM[{operand}]({val}) = {self.acc}"
                self.zf = (self.acc == 0)
            
            elif opcode == "JMP":
                self.pc = operand
                active_paths = ['IR_TO_BUS', 'BUS_TO_PC']
                active_components.extend(['IR', 'PC'])
                explanation = f"⚡ EXECUTE: Jump to address {operand}"
            
            elif opcode == "JZ":
                if self.zf:
                    self.pc = operand
                    active_paths = ['IR_TO_BUS', 'BUS_TO_PC']
                    active_components.extend(['IR', 'PC'])
                    explanation = f"⚡ EXECUTE: ZF=1, Jump to {operand}"
                else:
                    explanation = f"⚡ EXECUTE: ZF=0, No jump"
            
            elif opcode == "HLT":
                self.halted = True
                explanation = "⚡ EXECUTE: Halt CPU"
        
        # Advance pipeline stage
        self.pipeline_stage = (self.pipeline_stage + 1) % 3
        
        return {
            'stage': self.pipeline_stage,
            'explanation': explanation,
            'paths': active_paths,
            'components': active_components,
            'stage_name': stage_name,
            'mode': self.current_instruction.get('mode', 'direct')
        }

    def step(self):
        """Execute one complete instruction (all 3 pipeline stages)."""
        results = []
        for _ in range(3):
            if self.halted:
                break
            result = self.step_pipeline()
            results.append(result)
        
        # Return the execute stage result for visualization
        return results[-1] if results else {
            'stage': 'HALTED',
            'explanation': 'CPU halted',
            'paths': [],
            'components': [],
            'mode': 'direct'
        }
