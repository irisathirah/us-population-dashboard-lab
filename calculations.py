"""Pure calculation functions for the MAXD 5213 rental calculator.

All currency values are treated as currency units (RM by default).
Rates entered by the user are annual percentages, e.g. 5.0 means 5%.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RentalResults:
    house_price: float
    monthly_rent: float
    down_payment: float
    down_payment_percentage: float
    loan_principal: float
    principal_percentage: float
    monthly_mortgage: float
    monthly_rent_to_value_percentage: float
    annual_gross_rental: float
    annual_profit: float
    monthly_cash_flow: float
    monthly_taxes: float
    loan_term_years: int
    annual_interest_percentage: float


def calculate_mortgage(principal: float, annual_interest_percentage: float, years: int) -> float:
    """Return a standard fully-amortizing fixed monthly mortgage payment.

    Payment = P*r / (1 - (1+r)^(-n)), where r = annual_rate / 12,
    n = years * 12. The zero-interest and zero-principal cases are handled.
    """
    if principal < 0 or annual_interest_percentage < 0 or years <= 0:
        raise ValueError("Principal and interest must not be negative, and years must be positive.")
    if principal == 0:
        return 0.0
    n = years * 12
    r = annual_interest_percentage / 100.0 / 12.0
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** (-n))


def calculate_rental(
    house_price: float,
    monthly_rent: float,
    down_payment: float,
    loan_term_years: int,
    annual_interest_percentage: float,
    monthly_taxes: float,
) -> RentalResults:
    """Calculate all seven outputs requested in the lab handout."""
    if house_price <= 0:
        raise ValueError("House price must be greater than zero.")
    if not 0 <= down_payment <= house_price:
        raise ValueError("Down payment must be between zero and the house price.")
    if monthly_rent < 0 or monthly_taxes < 0:
        raise ValueError("Rent and taxes must not be negative.")
    principal = house_price - down_payment
    mortgage = calculate_mortgage(principal, annual_interest_percentage, loan_term_years)
    gross = monthly_rent * 12
    profit = gross - ((mortgage + monthly_taxes) * 12)
    return RentalResults(
        house_price=house_price,
        monthly_rent=monthly_rent,
        down_payment=down_payment,
        down_payment_percentage=down_payment / house_price * 100,
        loan_principal=principal,
        principal_percentage=principal / house_price * 100,
        monthly_mortgage=mortgage,
        monthly_rent_to_value_percentage=monthly_rent / house_price * 100,
        annual_gross_rental=gross,
        annual_profit=profit,
        monthly_cash_flow=monthly_rent - mortgage - monthly_taxes,
        monthly_taxes=monthly_taxes,
        loan_term_years=loan_term_years,
        annual_interest_percentage=annual_interest_percentage,
    )


def amortization_schedule(principal: float, annual_interest_percentage: float, years: int) -> list[dict]:
    """Return a monthly amortization schedule for a fixed-rate loan."""
    if principal <= 0:
        return []
    monthly_payment = calculate_mortgage(principal, annual_interest_percentage, years)
    monthly_rate = annual_interest_percentage / 100.0 / 12.0
    remaining = principal
    rows: list[dict] = []
    for month in range(1, years * 12 + 1):
        interest = remaining * monthly_rate
        principal_repaid = min(remaining, monthly_payment - interest)
        actual_payment = interest + principal_repaid
        remaining = max(0.0, remaining - principal_repaid)
        rows.append(
            {
                "Month": month,
                "Payment (RM)": round(actual_payment, 2),
                "Interest (RM)": round(interest, 2),
                "Principal repaid (RM)": round(principal_repaid, 2),
                "Remaining balance (RM)": round(remaining, 2),
            }
        )
    return rows
