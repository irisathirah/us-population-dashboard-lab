"""MAXD 5213 — Rental Real Estate Calculator (Streamlit).

Six user-controlled sliders and seven computed outputs follow the exercise PDF.
The optional interactive tabs provide additional financial intuition.
To run: python -m streamlit run app.py
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from calculations import amortization_schedule, calculate_rental


st.set_page_config(
    page_title="Rental Real Estate Calculator",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# All presentation elements are intentionally kept in a single app.py.
st.markdown(
    """
    <style>
      .block-container {max-width: 1360px; padding-top: 1.8rem; padding-bottom: 3rem;}
      h1, h2, h3 {letter-spacing: -0.025em;}
      div[data-testid="stMetric"] {
        padding: 14px 16px;
        border: 1px solid #e7e9ef;
        border-radius: 14px;
        background: #ffffff;
      }
      div[data-testid="stMetricLabel"] {font-weight: 600;}
      .lab-caption {font-size: .9rem; color: #667085;}
      .header-chip {
        display: inline-block; background: #fce6f0; color: #9f235d;
        border-radius: 999px; padding: .30rem .72rem;
        font-size: .78rem; font-weight: 750; letter-spacing: .05em;
      }
      .result-hero {
        padding: 20px 24px; border-radius: 17px;
        border: 1px solid #e9d6df;
        background: linear-gradient(120deg, #fff2f8 0%, #ffffff 100%);
      }
      .result-hero .eyebrow {color: #814360; font-size: .85rem; font-weight: 700;}
      .result-hero .figure {font-size: clamp(1.8rem, 3vw, 2.7rem); font-weight: 800; margin: .12rem 0;}
      .result-hero .caption {font-size: .88rem; color: #667085;}
      [data-testid="stHorizontalBlock"] {align-items: start;}
      div[data-testid="stSlider"] {padding-bottom: .35rem;}
      @media(max-width: 680px) {.block-container{padding-top: 1.0rem;} }
    </style>
    """,
    unsafe_allow_html=True,
)


def money(amount: float) -> str:
    """Format currency amounts with no cents for the headline metrics."""
    return f"RM {amount:,.0f}"


def reset_inputs() -> None:
    """Reset the six sliders to the sample values from Figure 1."""
    for name in ("house_price", "monthly_rent", "down_payment", "loan_years", "annual_rate", "monthly_taxes"):
        st.session_state.pop(name, None)


st.markdown('<span class="header-chip">MAXD 5213 · STREAMLIT LAB</span>', unsafe_allow_html=True)

st.title("🏡 Rental Real Estate Calculator")

st.markdown("**Developed by:** Nur Ain Athirah Binti Mohd Hanafi")
st.markdown("**Matric Number:** M152520013")
st.caption("MAXD 5213 – Special Topics in Applied Data Science")

st.divider()

st.caption("Explore how price, rent, down payment, loan terms and tax affect annual rental profit.")

head_left, head_right = st.columns([4, 1])
with head_left:
    st.write("**Live calculator** · All results update automatically when you move a slider.")
with head_right:
    st.button("↺ Reset example", type="secondary", on_click=reset_inputs, use_container_width=True)

left, right = st.columns([0.95, 1.7], gap="large")

with left:
    with st.container(border=True):
        st.subheader("Adjust your property")
        st.caption("Six interactive inputs from the lab exercise")
        house_price = st.slider(
            "House Price (RM)", min_value=200_000, max_value=2_000_000,
            value=500_000, step=10_000, key="house_price",
            help="The value of the property.",
        )
        monthly_rent = st.slider(
            "Monthly Rent (RM)", min_value=1_000, max_value=10_000,
            value=3_000, step=100, key="monthly_rent",
            help="The monthly rent charged to the tenant.",
        )
        # The maximum follows the selected house price to prevent impossible loans.
        down_payment = st.slider(
            "Down Payment (RM)", min_value=0, max_value=int(house_price),
            value=min(100_000, int(house_price)), step=1_000, key="down_payment",
            help="Upfront amount paid toward the property's purchase price.",
        )
        loan_years = st.slider(
            "Loan Term (years)", min_value=1, max_value=30,
            value=30, step=1, key="loan_years",
        )
        annual_rate = st.slider(
            "Annual Interest (%)", min_value=0.0, max_value=10.0,
            value=5.0, step=0.05, key="annual_rate",
            help="Annual interest rate. 5.0 represents five percent per year.",
        )
        monthly_taxes = st.slider(
            "Monthly Taxes (RM)", min_value=0, max_value=1_000,
            value=250, step=10, key="monthly_taxes",
            help="Property-related monthly taxes as specified by the lab exercise.",
        )
        st.caption("Move any slider to instantly recalculate the results.")

result = calculate_rental(
    house_price=house_price,
    monthly_rent=monthly_rent,
    down_payment=down_payment,
    loan_term_years=loan_years,
    annual_interest_percentage=annual_rate,
    monthly_taxes=monthly_taxes,
)

with right:
    st.subheader("Your investment snapshot")
    st.caption("Calculated from the six inputs on the left.")

    a, b = st.columns(2, gap="small")
    with a:
        st.metric("House Price", money(result.house_price), border=False)
        st.metric("Principal (Loan Amount)", money(result.loan_principal))
        st.metric("Annual Gross Rental", money(result.annual_gross_rental))
    with b:
        st.metric("Down Payment", money(result.down_payment), delta=f"{result.down_payment_percentage:.1f}% of price", delta_color="off")
        st.metric("Monthly Mortgage", f"RM {result.monthly_mortgage:,.2f}")
        st.metric("Monthly Rent-to-Value", f"{result.monthly_rent_to_value_percentage:.2f}%")

    good = result.annual_profit >= 0
    sign_color = "#176b49" if good else "#a32242"
    st.markdown(
        f"""
        <div class="result-hero" style="margin-top:14px;">
            <div class="eyebrow">ANNUAL PROFIT · YEARLY RENTAL CASH FLOW</div>
            <div class="figure" style="color:{sign_color};">RM {result.annual_profit:,.2f}</div>
            <div class="caption">Annual gross rental − 12 × (monthly mortgage + monthly taxes)</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption(f"Estimated monthly cash flow: **RM {result.monthly_cash_flow:,.2f}** · Excludes maintenance, vacancy, insurance and other costs.")

st.divider()
st.subheader("Explore the calculations")
cash_tab, loan_tab, formula_tab = st.tabs(["📈 12-month cash flow", "🏦 Loan schedule", "🧮 Formula & assumptions"])

with cash_tab:
    months = list(range(1, 13))
    df_cash = pd.DataFrame(
        {
            "Month": months,
            "Cumulative rental income (RM)": [round(result.monthly_rent * m, 2) for m in months],
            "Cumulative mortgage + taxes (RM)": [round((result.monthly_mortgage + result.monthly_taxes) * m, 2) for m in months],
            "Cumulative net cash flow (RM)": [round(result.monthly_cash_flow * m, 2) for m in months],
        }
    )
    st.line_chart(
        df_cash,
        x="Month",
        y=["Cumulative rental income (RM)", "Cumulative mortgage + taxes (RM)", "Cumulative net cash flow (RM)"],
        height=320,
    )
    st.download_button(
        "Download 12-month cash flow (CSV)",
        data=df_cash.to_csv(index=False).encode("utf-8"),
        file_name="rental_cash_flow_12_months.csv",
        mime="text/csv",
    )

with loan_tab:
    if result.loan_principal == 0:
        st.info("No mortgage is required because the down payment covers the full house price.")
    else:
        schedule = pd.DataFrame(amortization_schedule(result.loan_principal, annual_rate, loan_years))
        b1, b2 = st.columns(2)
        b1.metric("Total loan interest", money(float(schedule["Interest (RM)"].sum())))
        b2.metric("Total bank repayments", money(float(schedule["Payment (RM)"].sum())))
        st.line_chart(schedule, x="Month", y="Remaining balance (RM)", height=280)
        st.dataframe(schedule, hide_index=True, use_container_width=True, height=260)
        st.download_button(
            "Download full amortization table (CSV)",
            data=schedule.to_csv(index=False).encode("utf-8"),
            file_name="mortgage_amortization.csv",
            mime="text/csv",
        )

with formula_tab:
    st.markdown("""
    **Formulae specified in the lab exercise:**
    1. **Loan principal** = House price − Down payment.
    2. **Down payment percentage** = (Down payment ÷ House price) × 100%.
    3. **Monthly rent-to-value** = (Monthly rent ÷ House price) × 100%.
    4. **Annual gross rental** = Monthly rent × 12.
    5. **Annual profit** = Annual gross rental − 12 × (Monthly mortgage + Monthly taxes).
    6. **Monthly mortgage** uses the standard fixed-rate amortization formula below.
    """)
    st.latex(r"M = \frac{P\,r}{1-(1+r)^{-n}},\quad r=\frac{\mathrm{annual\ rate}}{12},\quad n=12\times\mathrm{years}")
    st.info("If the annual interest rate is zero, monthly mortgage = principal ÷ total months. If the principal is zero, the mortgage is zero.")
    st.warning("This is a teaching calculator. Annual profit follows the PDF's simplified formula and is not a complete real-estate investment appraisal. It does not deduct insurance, repairs, vacancy periods, purchase fees or income tax.")

st.divider()
st.caption("MAXD 5213 | Special Topics in Applied Data Science · Prepared as a Streamlit interactive lab exercise")
