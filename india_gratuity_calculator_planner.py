"""India Gratuity Calculator & Planner (estimate, not legal advice)."""
import math
from dataclasses import dataclass

TAX_EXEMPT_CAP = 2000000     # Rs 20 lakh
MIN_YEARS = 5

@dataclass
class GratuityResult:
    years_counted: int
    eligible: bool
    amount: float
    taxable: float

def counted_years(years, months):
    """Service over 6 months in the final year rounds up."""
    return years + (1 if months > 6 else 0)

def gratuity(last_basic_da, years, months=0, covered=True):
    total_years = counted_years(years, months)
    eligible = (years >= MIN_YEARS) or (years == 4 and months >= 8)
    if not eligible:
        return GratuityResult(total_years, False, 0.0, 0.0)
    if covered:
        amount = (15 / 26) * last_basic_da * total_years
    else:
        amount = (15 / 30) * last_basic_da * total_years
    taxable = max(0.0, amount - TAX_EXEMPT_CAP)
    return GratuityResult(total_years, True, amount, taxable)

def required_salary_for_target(target, years):
    return target * 26 / (15 * years)

def future_gratuity(current_basic_da, years_done, extra_years, hike=0.08):
    future_salary = current_basic_da * (1 + hike) ** extra_years
    return gratuity(future_salary, years_done + extra_years), future_salary

def monthly_accrual(basic_da):
    """Employers often accrue about 4.81% of basic+DA."""
    return basic_da * 0.0481

def main():
    print("=== India Gratuity Calculator & Planner (estimate) ===")
    basic, years, months = 60000, 10, 7
    res = gratuity(basic, years, months)
    print(f"Last basic+DA Rs {basic:,}/month, service {years} yrs {months} months")
    print(f"Years counted (rounding rule): {res.years_counted}")
    print(f"Eligible: {res.eligible}")
    print(f"Gratuity = 15/26 x {basic:,} x {res.years_counted} = Rs {res.amount:,.0f}")
    print(f"Tax-exempt up to Rs {TAX_EXEMPT_CAP:,}; taxable part Rs {res.taxable:,.0f}")
    print(f"Monthly accrual at 4.81%: Rs {monthly_accrual(basic):,.0f}")
    print("\nEligibility checks:")
    for y, m in [(3, 0), (4, 7), (4, 9), (5, 0), (7, 6), (7, 7)]:
        r = gratuity(basic, y, m)
        print(f"  {y} yrs {m} months -> eligible {r.eligible}, Rs {r.amount:,.0f}")
    print("\nIf you stay longer (8% yearly hike on basic+DA):")
    for extra in (0, 2, 5, 10, 15):
        r, salary = future_gratuity(basic, years, extra)
        print(f"  +{extra:2d} yrs: salary Rs {salary:,.0f}, gratuity Rs {r.amount:,.0f}, "
              f"taxable Rs {r.taxable:,.0f}")
    print("\nGratuity by last salary (20 years service):")
    for salary in (30000, 50000, 80000, 120000, 200000):
        r = gratuity(salary, 20)
        print(f"  Rs {salary:>7,}/month -> Rs {r.amount:>11,.0f} (taxable Rs {r.taxable:,.0f})")
    print(f"\nSalary needed for Rs 20 lakh gratuity in 15 years: "
          f"Rs {required_salary_for_target(2000000, 15):,.0f}/month")
    print("Note: estimate only; actual rules depend on employer coverage.")

if __name__ == "__main__":
    main()

def gratuity_forfeiture_note():
    return ("Gratuity can be forfeited partly or fully for proven misconduct "
            "causing damage, or termination for riotous conduct.")

def compare_covered_vs_not(basic_da, years):
    covered = gratuity(basic_da, years, covered=True)
    not_covered = gratuity(basic_da, years, covered=False)
    return covered.amount, not_covered.amount

def years_for_target(basic_da, target):
    amount_per_year = (15 / 26) * basic_da
    return math.ceil(target / amount_per_year)

def death_or_disablement_note():
    return "On death or disablement, the 5-year minimum service does not apply."

def extra_demo():
    print("\nExtra checks:")
    covered, not_covered = compare_covered_vs_not(60000, 15)
    print(f"  Covered (15/26) Rs {covered:,.0f} vs not covered (15/30) Rs {not_covered:,.0f}")
    print(f"  Years needed at Rs 60,000 basic for Rs 10 lakh: {years_for_target(60000, 1000000)}")
    print(" ", gratuity_forfeiture_note())
    print(" ", death_or_disablement_note())
    for salary in (25000, 40000, 75000):
        for yrs in (5, 10, 25):
            r = gratuity(salary, yrs)
            print(f"  Salary Rs {salary:,}, {yrs} yrs -> Rs {r.amount:,.0f}")

if __name__ == "__main__":
    extra_demo()
