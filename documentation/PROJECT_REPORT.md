# DIGITAL LOGIC DESIGN STUDIO
## Capstone Project Report

**Student Name:** ____________________  
**Roll Number:** ____________________  
**Programme / Section:** ____________________  
**Course:** Digital Logic Design  
**Faculty:** ____________________  
**Submission Date:** 27 November 2026

---

## 1. Abstract
Digital Logic Design Studio is a software-based educational platform developed using Python and Streamlit. It brings together number-system conversion, logic-gate evaluation, combinational circuits, sequential-logic models and a finite-state-machine traffic-light demonstration. The platform provides interactive inputs and displays outputs and truth tables so that learners can observe fundamental digital-system behaviour.

## 2. Problem Definition
Digital logic topics are often taught as separate theoretical exercises. Students may find it difficult to connect number representation, Boolean operations, arithmetic circuits, state storage and state-machine behaviour in one learning environment. This project addresses that learning need by providing a single interactive platform for small, reproducible simulations.

## 3. Objectives
1. Convert values between binary, octal, decimal and hexadecimal.
2. Convert binary numbers to Gray code and Gray code to binary.
3. Evaluate common logic gates and generate truth tables.
4. Model half adders, full adders and a 2:1 multiplexer.
5. Demonstrate a D flip-flop and binary counter using clock-step inputs.
6. Model a four-state traffic-light controller using an FSM.
7. organize source code into reusable modules and verify key behaviour with unit tests.

## 4. System Design
The application uses a modular architecture:
- Presentation layer: Streamlit interface in `app.py`.
- Conversion module: `modules/converter.py`.
- Boolean logic module: `modules/logic_gates.py`.
- Combinational module: `modules/combinational.py`.
- Sequential module: `modules/sequential.py`.
- FSM module: `modules/fsm.py`.
- Verification: automated tests in `tests/test_project.py`.

User inputs are passed to the relevant module. Each module validates inputs, computes a result and returns it to the interface for display.

## 5. Module Design and Theory

### 5.1 Number and Code Conversion
The converter supports bases 2, 8, 10 and 16 for non-negative integers. Conversion uses repeated division by the target base. Binary-to-Gray conversion uses `G = B XOR (B shifted right by 1)`. Gray-to-binary conversion uses cumulative XOR from the most significant bit.

### 5.2 Logic Gates
The platform models AND, OR, NOT, NAND, NOR, XOR and XNOR. For two-input gates, the truth table covers all four possible input pairs. NOT has two input cases.

### 5.3 Combinational Circuits
A half adder has `Sum = A XOR B` and `Carry = A AND B`. A full adder adds A, B and carry-in; its sum is the least significant bit of the total and carry-out is the remaining bit. The 2:1 multiplexer selects I0 when select is 0 and I1 when select is 1.

### 5.4 Sequential Logic
The D flip-flop model updates Q to D on an explicitly invoked rising clock edge. The binary counter increments once per simulated clock step and wraps around after `2^n - 1`. These are conceptual models, not transistor-level or timing-accurate circuit simulations.

### 5.5 Finite State Machine
The traffic-light controller is a Moore-style FSM: outputs depend on the current state. State sequence:
`NS_GREEN → NS_YELLOW → EW_GREEN → EW_YELLOW → NS_GREEN`.
At each step, the FSM advances to the next state. The north-south and east-west output pairs are set by the state table in `modules/fsm.py`.

## 6. Testing and Verification
Automated unit tests cover:
- Base conversion examples (binary 110110 = decimal 54; decimal 255 = hexadecimal FF).
- Gray-code round-trip conversion.
- Representative AND, XOR and NOT gate outputs.
- Half-adder and full-adder outputs.
- Multiplexer selection.
- D flip-flop and counter state updates.
- FSM state transition and output mapping.

Run tests with:
`python -m unittest discover -s tests -v`

## 7. Expected Results
The user can select a module, enter valid digital inputs and view computed outputs. Logic-gate truth tables are displayed in tabular form. Sequential models change state only when the user triggers a clock step. The FSM cycles through its four predefined states and displays the corresponding signal outputs.

## 8. Practical Observations
The project demonstrates the relationship between Boolean functions and truth tables, arithmetic logic and binary outputs, and clocked state changes. Modular implementation makes it easier to test each topic independently and extend the platform later.

**Evidence to add before final submission:** Insert screenshots from your own running application for (1) number conversion, (2) gate truth table, (3) adder output, (4) counter/flip-flop, and (5) traffic-light FSM. Do not claim screenshots or physical experiments that were not performed.

## 9. Limitations
This prototype is intended for education. It does not model gate propagation delay, power, voltage levels, electrical loading, metastability, physical wiring or real sensors. The traffic-light sequence is not suitable for real traffic control. No physical hardware experiment is claimed in this report.

## 10. Future Scope
Possible extensions include timing-diagram visualization, Karnaugh-map simplification, more flip-flop types, registers, encoders/decoders, configurable FSM transition tables, Verilog export and microcontroller interfacing.

## 11. Conclusion
Digital Logic Design Studio combines several foundational digital-logic topics in one interactive application. It provides a structured environment for conversion, Boolean logic, combinational circuits, sequential state models and FSM demonstration. The automated tests provide repeatable checks of core calculations and state transitions.

## 12. References
1. M. Morris Mano and Michael D. Ciletti, *Digital Design*, Pearson.
2. Thomas L. Floyd, *Digital Fundamentals*, Pearson.
3. Python documentation: https://docs.python.org/3/
4. Streamlit documentation: https://docs.streamlit.io/
