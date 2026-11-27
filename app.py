import streamlit as st
import pandas as pd
from modules.converter import convert_number, binary_to_gray, gray_to_binary
from modules.logic_gates import gate_output, truth_table
from modules.combinational import half_adder, full_adder, multiplexer_2to1
from modules.sequential import DFlipFlop, BinaryCounter
from modules.fsm import TrafficLightFSM

st.set_page_config(page_title="Digital Logic Design Studio", page_icon="🔌", layout="wide")
st.title("🔌 Digital Logic Design Studio")
st.caption("An educational simulator for number systems, logic gates, arithmetic circuits, sequential circuits and FSMs.")
st.info("This is a software simulation. It does not control or certify real traffic signals or physical hardware.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Number Converter", "Logic Gates", "Combinational", "Sequential", "Traffic FSM"
])

with tab1:
    st.subheader("Number and Code Conversion")
    c1, c2, c3 = st.columns(3)
    with c1:
        value = st.text_input("Input value", "110110")
    with c2:
        src = st.selectbox("From base", [2, 8, 10, 16], index=0)
    with c3:
        dst = st.selectbox("To base", [2, 8, 10, 16], index=2)
    if st.button("Convert", key="convert"):
        try:
            st.success(f"Result: {convert_number(value, src, dst)}")
        except Exception as e:
            st.error(str(e))
    binary = st.text_input("Binary input for Gray conversion", "110110")
    if st.button("Binary → Gray"):
        try: st.success(binary_to_gray(binary))
        except Exception as e: st.error(str(e))
    gray = st.text_input("Gray input for binary conversion", "101101")
    if st.button("Gray → Binary"):
        try: st.success(gray_to_binary(gray))
        except Exception as e: st.error(str(e))

with tab2:
    st.subheader("Logic Gate Simulator")
    gate = st.selectbox("Select gate", ["AND", "OR", "NOT", "NAND", "NOR", "XOR", "XNOR"])
    a = st.selectbox("Input A", [0, 1], key="gate_a")
    b = st.selectbox("Input B", [0, 1], key="gate_b", disabled=(gate == "NOT"))
    st.metric("Output", gate_output(gate, a, b))
    rows = truth_table(gate)
    cols = ["A", "Output"] if gate == "NOT" else ["A", "B", "Output"]
    st.dataframe(pd.DataFrame(rows, columns=cols), use_container_width=True)

with tab3:
    st.subheader("Combinational Logic")
    kind = st.radio("Circuit", ["Half Adder", "Full Adder", "2:1 Multiplexer"], horizontal=True)
    x, y = st.columns(2)
    with x: a = st.selectbox("A / I0", [0, 1], key="comb_a")
    with y: b = st.selectbox("B / I1", [0, 1], key="comb_b")
    if kind == "Half Adder":
        st.json(half_adder(a, b))
    elif kind == "Full Adder":
        cin = st.selectbox("Carry in", [0, 1])
        st.json(full_adder(a, b, cin))
    else:
        sel = st.selectbox("Select", [0, 1])
        st.metric("Output", multiplexer_2to1(a, b, sel))
    st.caption("Half adder: Sum = A XOR B; Carry = A AND B. Full adder adds A, B and carry-in.")

with tab4:
    st.subheader("Sequential Logic")
    st.write("D flip-flop: output Q updates to D on a simulated rising clock edge.")
    d = st.selectbox("D input", [0, 1])
    if "dff" not in st.session_state: st.session_state.dff = DFlipFlop()
    if st.button("Apply rising clock edge"):
        st.session_state.dff.clock_rising_edge(d)
    st.metric("Flip-flop Q", st.session_state.dff.q)
    st.divider()
    bits = st.selectbox("Counter width", [2, 3, 4, 5], index=1)
    if "counter" not in st.session_state or st.session_state.counter.bits != bits:
        st.session_state.counter = BinaryCounter(bits)
    if st.button("Clock counter"):
        st.session_state.counter.tick()
    st.metric("Counter value (binary)", format(st.session_state.counter.count, f"0{bits}b"))
    if st.button("Reset counter"):
        st.session_state.counter.count = 0

with tab5:
    st.subheader("Finite State Machine: Traffic Light Controller")
    if "fsm" not in st.session_state: st.session_state.fsm = TrafficLightFSM()
    fsm = st.session_state.fsm
    left, right = st.columns(2)
    with left:
        st.metric("Current state", fsm.state)
        if st.button("Advance one clock / time step"):
            fsm.tick()
        if st.button("Reset FSM"):
            st.session_state.fsm = TrafficLightFSM()
            fsm = st.session_state.fsm
    with right:
        outputs = fsm.outputs()
        st.write("North–South:", outputs["north_south"])
        st.write("East–West:", outputs["east_west"])
    st.write("State sequence: NS_GREEN → NS_YELLOW → EW_GREEN → EW_YELLOW → repeat")
    st.caption("For classroom demonstration only. Real road-signal systems require certified safety engineering and fail-safe hardware.")

st.divider()
st.caption("Digital Logic Design Studio | Student capstone prototype")
