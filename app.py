import streamlit as st
from calculator import OPERATIONS, OP_SYMBOLS, calculate

# Page setup
st.set_page_config(
    page_title="ProCalc - Smart Calculator",
    page_icon="⚡",
    layout="wide",
)

# Modern UI Styling
st.markdown(
    """
    <style>
    /* Main container styling */
    .main {
        background: radial-gradient(circle at top right, #1e293b, #0f172a);
    }
    
    /* Glassmorphism card */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 2rem;
    }
    
    /* Gradient text */
    .gradient-text {
        background: linear-gradient(90deg, #38bdf8 0%, #818cf8 50%, #c084fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    
    /* Result display */
    .result-display {
        background: rgba(0, 0, 0, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin-top: 1.5rem;
        border-left: 4px solid #38bdf8;
    }
    
    /* Utility classes */
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(56, 189, 248, 0.2);
    }
    
    /* History item */
    .history-item {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 0.75rem;
        margin-bottom: 0.5rem;
        border-left: 3px solid #818cf8;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Session state initialization
if "history" not in st.session_state:
    st.session_state.history = []
if "last_result" not in st.session_state:
    st.session_state.last_result = 0.0

# Sidebar for History
with st.sidebar:
    st.markdown("### 🕒 Calculation History")
    if st.session_state.history:
        if st.button("🗑️ Clear History"):
            st.session_state.history = []
            st.rerun()
        
        for idx, item in enumerate(st.session_state.history[:20]):
            with st.container():
                st.markdown(
                    f"<div class='history-item'>"
                    f"<small style='color: #94a3b8;'>{item['time']}</small><br>"
                    f"<b>{item['expr']}</b> = <span style='color: #38bdf8;'>{item['result']:g}</span>"
                    f"</div>",
                    unsafe_allow_html=True
                )
    else:
        st.info("No calculations yet. Start crunching some numbers!")

# Main Layout
col_main, col_spacer = st.columns([2, 1])

with col_main:
    st.markdown("<h1 class='gradient-text'>ProCalc</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; font-size: 1.1rem;'>The ultimate smart calculator for precision and speed.</p>", unsafe_allow_html=True)
    
    with st.container():
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        
        # Input Section
        c1, c2 = st.columns(2)
        with c1:
            val1 = st.number_input("First Number (A)", value=st.session_state.last_result, step=1.0, format="%g", help="Use the result of your last calculation by default!")
        with c2:
            # Check if selected op is unary to disable second input
            # We'll handle this dynamically in the UI logic below
            pass

        # Operation Grid
        st.write("---")
        st.markdown("#### Choose Operation")
        
        # Group operations for grid display
        op_groups = [OPERATIONS[i:i+3] for i in range(0, len(OPERATIONS), 3)]
        
        selected_op = None
        for group in op_groups:
            cols = st.columns(len(group))
            for i, (label, _, is_unary) in enumerate(group):
                if cols[i].button(label, use_container_width=True):
                    selected_op = label
                    # Store selected op details
                    st.session_state.current_op_is_unary = is_unary

        # Second number input (show only if not unary or if we haven't clicked a button yet)
        val2 = 0.0
        # Check the current state of selected operation (if any)
        # Note: Streamlit resets on button click, so we need to capture the state
        is_unary_active = False
        # We can optimize this by finding if any button clicked was unary
        # But for simplicity, we'll just show it and handle the logic in calculation
        
        with c2:
            val2 = st.number_input("Second Number (B)", value=0.0, step=1.0, format="%g")

        # Performance calculation
        if selected_op:
            try:
                result = calculate(selected_op, float(val1), float(val2))
                symbol = OP_SYMBOLS.get(selected_op, "")
                
                is_unary = next(op[2] for op in OPERATIONS if op[0] == selected_op)
                if is_unary:
                    expr = f"{symbol}({val1})"
                else:
                    expr = f"{val1} {symbol} {val2}"
                
                from datetime import datetime
                time_str = datetime.now().strftime("%H:%M:%S")
                
                st.session_state.history.insert(0, {"expr": expr, "result": result, "time": time_str})
                st.session_state.last_result = result
                
                # Success Display
                st.balloons()
                st.markdown(
                    f"<div class='result-display'>"
                    f"<span style='color: #94a3b8; font-size: 0.9rem;'>RESULT</span><br>"
                    f"<h2 style='margin: 0; font-family: monospace;'>{expr} = <span style='color: #38bdf8;'>{result:g}</span></h2>"
                    f"</div>",
                    unsafe_allow_html=True
                )
                
            except ZeroDivisionError as e:
                st.error(f"Arithmetic Error: {e}", icon="🚫")
            except ValueError as e:
                st.error(f"Invalid Input: {e}", icon="⚠️")
            except Exception as e:
                st.error(f"Unexpected Error: {e}", icon="🔥")

        st.markdown("</div>", unsafe_allow_html=True)

# Aesthetic Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()
f1, f2, f3 = st.columns(3)
with f1:
    st.markdown("⭐ **CODSOFT Internship**")
with f2:
    st.markdown("🛠️ **Task 2: Advanced Calculator**")
with f3:
    st.markdown("✨ **Premium UI Edition**")

