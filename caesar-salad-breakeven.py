# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "altair>=6.0.0",
#     "marimo>=0.19.10",
#     "polars>=1.18.0",
#     "pyzmq>=27.1.0",
#     "wigglystuff",
# ]
# ///

import marimo

__generated_with = "0.19.11"
app = marimo.App(width="medium")


@app.cell
def _():
    import math

    import marimo as mo
    import altair as alt
    import polars as pl
    from wigglystuff import TangleSlider

    return TangleSlider, alt, mo, pl


@app.cell(hide_code=True)
def _(TangleSlider, mo):
    kit_price = mo.ui.anywidget(
        TangleSlider(
            amount=3.25,
            min_value=1.50,
            max_value=7.00,
            step=0.05,
            prefix="£",
            digits=2,
        )
    )
    kit_per_week = mo.ui.anywidget(
        TangleSlider(amount=2.0, min_value=0.5, max_value=7.0, step=0.5, digits=1)
    )
    kit_per_week_unc = mo.ui.anywidget(
        TangleSlider(amount=1.0, min_value=0.0, max_value=3.0, step=0.5, digits=1)
    )

    kit_text = mo.md(f"""
    **Tesco Caesar Salad Kit**

    You buy about {kit_per_week} caesar salad kits per week at {kit_price} each.
    Some weeks more, some less — the real number varies by about ±{kit_per_week_unc} per week.
    """)
    return kit_per_week, kit_per_week_unc, kit_price, kit_text


@app.cell(hide_code=True)
def _(TangleSlider, mo):
    # Pantry staples (the "upfront investment" — bought in bulk, last many salads)
    parmesan_price = mo.ui.anywidget(
        TangleSlider(
            amount=3.50, min_value=2.00, max_value=6.00, step=0.10, prefix="£", digits=2
        )
    )
    parmesan_servings = mo.ui.anywidget(
        TangleSlider(amount=8, min_value=4, max_value=15, step=1, digits=0)
    )
    olive_oil_price = mo.ui.anywidget(
        TangleSlider(
            amount=5.00, min_value=2.50, max_value=10.00, step=0.25, prefix="£", digits=2
        )
    )
    olive_oil_servings = mo.ui.anywidget(
        TangleSlider(amount=30, min_value=10, max_value=60, step=5, digits=0)
    )
    anchovies_price = mo.ui.anywidget(
        TangleSlider(
            amount=2.00, min_value=1.00, max_value=4.00, step=0.10, prefix="£", digits=2
        )
    )
    anchovies_servings = mo.ui.anywidget(
        TangleSlider(amount=5, min_value=2, max_value=10, step=1, digits=0)
    )
    garlic_price = mo.ui.anywidget(
        TangleSlider(
            amount=0.50, min_value=0.20, max_value=1.50, step=0.05, prefix="£", digits=2
        )
    )
    garlic_servings = mo.ui.anywidget(
        TangleSlider(amount=10, min_value=4, max_value=20, step=1, digits=0)
    )
    crouton_price = mo.ui.anywidget(
        TangleSlider(
            amount=1.20, min_value=0.50, max_value=3.00, step=0.10, prefix="£", digits=2
        )
    )
    crouton_servings = mo.ui.anywidget(
        TangleSlider(amount=4, min_value=2, max_value=8, step=1, digits=0)
    )

    # Fresh per-salad ingredients
    lettuce_price = mo.ui.anywidget(
        TangleSlider(
            amount=0.65, min_value=0.40, max_value=1.50, step=0.05, prefix="£", digits=2
        )
    )
    lettuce_servings = mo.ui.anywidget(
        TangleSlider(amount=2, min_value=1, max_value=4, step=1, digits=0)
    )
    lemon_price = mo.ui.anywidget(
        TangleSlider(
            amount=0.30, min_value=0.15, max_value=0.80, step=0.05, prefix="£", digits=2
        )
    )
    lemon_servings = mo.ui.anywidget(
        TangleSlider(amount=3, min_value=1, max_value=6, step=1, digits=0)
    )
    egg_price = mo.ui.anywidget(
        TangleSlider(
            amount=1.65, min_value=0.80, max_value=3.50, step=0.05, prefix="£", digits=2
        )
    )
    egg_count = mo.ui.anywidget(
        TangleSlider(amount=6, min_value=6, max_value=15, step=1, digits=0)
    )
    chicken_price = mo.ui.anywidget(
        TangleSlider(
            amount=3.80, min_value=2.00, max_value=7.00, step=0.10, prefix="£", digits=2
        )
    )
    chicken_servings = mo.ui.anywidget(
        TangleSlider(amount=3, min_value=1, max_value=5, step=1, digits=0)
    )

    home_per_week = mo.ui.anywidget(
        TangleSlider(amount=2.0, min_value=0.5, max_value=7.0, step=0.5, digits=1)
    )
    home_per_week_unc = mo.ui.anywidget(
        TangleSlider(amount=1.0, min_value=0.0, max_value=3.0, step=0.5, digits=1)
    )
    ingredient_unc = mo.ui.anywidget(
        TangleSlider(amount=10, min_value=0, max_value=30, step=5, suffix="%", digits=0)
    )
    annual_inflation = mo.ui.anywidget(
        TangleSlider(
            amount=3.0, min_value=0.0, max_value=10.0, step=0.5, suffix="%", digits=1
        )
    )

    homemade_text = mo.md(f"""
    **Homemade Caesar Salad**

    Buying ingredients separately at Tesco. Per salad you need a share of:

    **Pantry staples** (bulk buys that last multiple salads):

    - Parmesan: {parmesan_price} block → {parmesan_servings} salads
    - Olive oil: {olive_oil_price} bottle → {olive_oil_servings} salads
    - Anchovies: {anchovies_price} tin → {anchovies_servings} salads
    - Garlic: {garlic_price} bulb → {garlic_servings} salads
    - Croutons: {crouton_price} bag → {crouton_servings} salads

    **Fresh ingredients** (bought regularly):

    - Romaine lettuce: {lettuce_price} → {lettuce_servings} salads
    - Lemon: {lemon_price} each → {lemon_servings} salads
    - Eggs: {egg_price} for {egg_count} (1 yolk per salad)
    - Chicken breast: {chicken_price} pack → {chicken_servings} salads

    You'd make about {home_per_week} salads per week, give or take ±{home_per_week_unc}. Ingredient prices can vary by about ±{ingredient_unc}. Assume annual inflation of {annual_inflation}.
    """)
    return (
        anchovies_price,
        anchovies_servings,
        annual_inflation,
        chicken_price,
        chicken_servings,
        crouton_price,
        crouton_servings,
        egg_count,
        egg_price,
        garlic_price,
        garlic_servings,
        home_per_week,
        home_per_week_unc,
        homemade_text,
        ingredient_unc,
        lemon_price,
        lemon_servings,
        lettuce_price,
        lettuce_servings,
        olive_oil_price,
        olive_oil_servings,
        parmesan_price,
        parmesan_servings,
    )


@app.cell(hide_code=True)
def _(mo):
    weeks_ahead = mo.ui.slider(
        start=26, stop=520, step=26, value=104, label="Weeks ahead", show_value=True
    )
    return (weeks_ahead,)


@app.cell
def _(
    anchovies_price,
    anchovies_servings,
    annual_inflation,
    chicken_price,
    chicken_servings,
    crouton_price,
    crouton_servings,
    egg_count,
    egg_price,
    garlic_price,
    garlic_servings,
    home_per_week,
    home_per_week_unc,
    ingredient_unc,
    kit_per_week,
    kit_per_week_unc,
    kit_price,
    lemon_price,
    lemon_servings,
    lettuce_price,
    lettuce_servings,
    olive_oil_price,
    olive_oil_servings,
    parmesan_price,
    parmesan_servings,
    pl,
    weeks_ahead,
):
    import random

    n_weeks = weeks_ahead.value
    weeks = list(range(n_weeks + 1))

    # Weekly inflation multiplier from annual rate
    weekly_inflation = (1 + annual_inflation.amount / 100) ** (1 / 52)

    # Ingredient cost per salad
    cost_parmesan = parmesan_price.amount / parmesan_servings.amount
    cost_olive_oil = olive_oil_price.amount / olive_oil_servings.amount
    cost_anchovies = anchovies_price.amount / anchovies_servings.amount
    cost_garlic = garlic_price.amount / garlic_servings.amount
    cost_croutons = crouton_price.amount / crouton_servings.amount
    cost_lettuce = lettuce_price.amount / lettuce_servings.amount
    cost_lemon = lemon_price.amount / lemon_servings.amount
    cost_egg = egg_price.amount / egg_count.amount
    cost_chicken = chicken_price.amount / chicken_servings.amount

    cost_per_salad = (
        cost_parmesan
        + cost_olive_oil
        + cost_anchovies
        + cost_garlic
        + cost_croutons
        + cost_lettuce
        + cost_lemon
        + cost_egg
        + cost_chicken
    )

    # Uncertainty half-ranges
    unc_frac = ingredient_unc.amount / 100
    kit_half = kit_per_week_unc.amount
    home_half = home_per_week_unc.amount

    # Weekly costs: min / mid / max from uniform bounds
    kit_weekly_mid = kit_price.amount * kit_per_week.amount
    kit_weekly_min = kit_price.amount * max(kit_per_week.amount - kit_half, 0)
    kit_weekly_max = kit_price.amount * (kit_per_week.amount + kit_half)

    home_weekly_mid = cost_per_salad * home_per_week.amount
    home_weekly_min = (
        cost_per_salad * (1 - unc_frac) * max(home_per_week.amount - home_half, 0)
    )
    home_weekly_max = (
        cost_per_salad * (1 + unc_frac) * (home_per_week.amount + home_half)
    )

    # Cumulative costs with inflation
    kit_mid = []
    kit_lo = []
    kit_hi = []
    home_mid = []
    home_lo = []
    home_hi = []
    breakeven_week = None

    for _w in weeks:
        _gw = (
            (weekly_inflation**_w - 1) / (weekly_inflation - 1)
            if weekly_inflation > 1.0001
            else float(_w)
        )
        kit_mid.append(kit_weekly_mid * _gw)
        kit_lo.append(kit_weekly_min * _gw)
        kit_hi.append(kit_weekly_max * _gw)
        home_mid.append(home_weekly_mid * _gw)
        home_lo.append(home_weekly_min * _gw)
        home_hi.append(home_weekly_max * _gw)

        if (
            breakeven_week is None
            and _w > 0
            and kit_weekly_mid * _gw <= home_weekly_mid * _gw
        ):
            # Homemade is more expensive — no breakeven
            pass
        elif (
            breakeven_week is None
            and _w > 0
            and kit_weekly_mid * _gw > home_weekly_mid * _gw
        ):
            # Kit costs more cumulatively — this IS the breakeven (week 1 if always cheaper)
            breakeven_week = _w

    # Set breakeven to week 1 if homemade is always cheaper
    if breakeven_week is None and home_weekly_mid < kit_weekly_mid:
        breakeven_week = 1

    savings_at_end = kit_mid[-1] - home_mid[-1]

    # Analytical insight: weekly savings
    savings_weekly_mid = kit_weekly_mid - home_weekly_mid
    savings_max = kit_weekly_max - home_weekly_min
    savings_min = kit_weekly_min - home_weekly_max

    # Monte Carlo break-even distribution
    random.seed(42)
    n_sim = 200_000
    breakeven_samples = []
    n_never = 0
    for _ in range(n_sim):
        _kl = kit_per_week.amount + random.uniform(-kit_half, kit_half)
        _hl = home_per_week.amount + random.uniform(-home_half, home_half)
        _im = 1.0 + random.uniform(-unc_frac, unc_frac)
        _savings = kit_price.amount * max(_kl, 0) - cost_per_salad * _im * max(_hl, 0)
        if _savings > 0:
            breakeven_samples.append(1)  # Saves from week 1 (no upfront cost)
        else:
            n_never += 1

    frac_cheaper = len(breakeven_samples) / n_sim

    # Since there's no upfront cost, the "break-even distribution" is really just
    # "probability homemade is cheaper in any given week"
    # For the histogram, show weekly savings distribution instead
    random.seed(42)
    savings_samples = []
    for _ in range(n_sim):
        _kl = kit_per_week.amount + random.uniform(-kit_half, kit_half)
        _hl = home_per_week.amount + random.uniform(-home_half, home_half)
        _im = 1.0 + random.uniform(-unc_frac, unc_frac)
        _s = kit_price.amount * max(_kl, 0) - cost_per_salad * _im * max(_hl, 0)
        savings_samples.append(_s)

    # Build histogram of weekly savings
    _hist_min = min(savings_samples)
    _hist_max = max(savings_samples)
    _n_bins = 100
    _bin_w = (_hist_max - _hist_min) / _n_bins
    _counts = [0] * _n_bins
    for _s in savings_samples:
        _idx = min(int((_s - _hist_min) / _bin_w), _n_bins - 1)
        _counts[_idx] += 1
    _total = n_sim * _bin_w
    savings_pdf_df = pl.DataFrame(
        {
            "weekly_savings": [_hist_min + (i + 0.5) * _bin_w for i in range(_n_bins)],
            "density": [c / _total for c in _counts],
        }
    )

    n = len(weeks)
    cost_df = pl.DataFrame(
        {
            "week": weeks * 2,
            "cost": kit_mid + home_mid,
            "low": kit_lo + home_lo,
            "high": kit_hi + home_hi,
            "strategy": ["Tesco kit"] * n + ["Homemade"] * n,
        }
    )
    return (
        breakeven_week,
        cost_df,
        cost_per_salad,
        frac_cheaper,
        n_weeks,
        savings_at_end,
        savings_pdf_df,
        savings_weekly_mid,
    )


@app.cell
def _(alt, breakeven_week, cost_df, n_weeks, pl):
    _layers = [
        alt.Chart(cost_df)
        .mark_area(opacity=0.15)
        .encode(
            x="week:Q",
            y="low:Q",
            y2="high:Q",
            color=alt.Color("strategy:N", legend=None),
        ),
        alt.Chart(cost_df)
        .mark_line(strokeWidth=2)
        .encode(
            x=alt.X(
                "week:Q", title="Week", scale=alt.Scale(domain=[0, n_weeks], nice=False)
            ),
            y=alt.Y("cost:Q", title="Cumulative Cost (£)"),
            color=alt.Color("strategy:N", title="Strategy"),
        ),
    ]

    if breakeven_week is not None and breakeven_week <= n_weeks:
        _be_cost = cost_df.filter(
            (pl.col("week") == breakeven_week) & (pl.col("strategy") == "Tesco kit")
        )["cost"][0]
        _layers.append(
            alt.Chart(pl.DataFrame({"week": [breakeven_week]}))
            .mark_rule(strokeDash=[4, 4], color="gray")
            .encode(x="week:Q")
        )
        _layers.append(
            alt.Chart(pl.DataFrame({"week": [breakeven_week], "cost": [_be_cost]}))
            .mark_point(size=100, color="black", filled=True)
            .encode(x="week:Q", y="cost:Q")
        )

    cumulative_chart = alt.layer(*_layers).properties(
        width=400,
        height=280,
        title="Cumulative Cost: Tesco Kit vs Homemade",
    )
    return (cumulative_chart,)


@app.cell
def _(alt, frac_cheaper, savings_pdf_df, savings_weekly_mid):
    _pct_text = f"{frac_cheaper:.0%} of weeks homemade is cheaper"

    _zero_rule = (
        alt.Chart({"values": [{"x": 0}]})
        .mark_rule(strokeDash=[4, 4], color="gray")
        .encode(x="x:Q")
    )

    savings_chart = (
        alt.Chart(savings_pdf_df)
        .mark_area(opacity=0.3, color="seagreen", clip=True)
        .encode(
            x=alt.X("weekly_savings:Q", title="Weekly savings (£) — positive = homemade wins"),
            y=alt.Y("density:Q", title="Density"),
        )
        + _zero_rule
    ).properties(
        width=400,
        height=200,
        title=f"Weekly savings distribution (mean ≈ £{savings_weekly_mid:.2f}/wk, {_pct_text})",
    )
    return (savings_chart,)


@app.cell(hide_code=True)
def _(
    cost_per_salad,
    frac_cheaper,
    kit_price,
    mo,
    n_weeks,
    savings_at_end,
    savings_weekly_mid,
):
    _verdict = "Homemade wins" if savings_weekly_mid > 0 else "Kit wins"

    summary_text = mo.md(f"""
    ## Summary

    | | |
    |---|---|
    | **Tesco kit price** | £{kit_price.amount:.2f} |
    | **Homemade cost per salad** | £{cost_per_salad:.2f} |
    | **Weekly savings (homemade)** | £{savings_weekly_mid:.2f} |
    | **Probability homemade is cheaper** | {frac_cheaper:.0%} |
    | **Cumulative savings after {n_weeks} weeks** | £{savings_at_end:,.2f} |
    | **Verdict** | {_verdict} |

    The shaded bands show the full range of uncertainty from consumption and ingredient price variation.
    """)
    return (summary_text,)


@app.cell(hide_code=True)
def _(
    cumulative_chart,
    homemade_text,
    kit_text,
    mo,
    savings_chart,
    summary_text,
    weeks_ahead,
):
    _title = mo.md(r"""
    ### Caesar Salad: Tesco Kit vs Homemade

    Grabbing a caesar salad kit from Tesco is convenient, but is it cheaper than buying the ingredients separately and making it yourself? Let's find out.
    """)

    mo.hstack(
        [
            mo.vstack(
                [_title, kit_text, homemade_text, weeks_ahead, summary_text], gap=0
            ),
            mo.vstack([cumulative_chart, savings_chart]),
        ],
        widths=[1, 1],
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Appendix: How It Works

    ### Cost model

    Unlike a bread machine (which has a large upfront cost), homemade salad has no fixed investment — it's purely a per-serving comparison. The weekly cost for each strategy is:

    $$C_{\text{kit}} = p_{\text{kit}} \cdot X, \qquad C_{\text{home}} = c_{\text{salad}} \cdot Y \cdot Z$$

    where $p_{\text{kit}}$ is the Tesco kit price, $c_{\text{salad}}$ is the sum of per-salad ingredient costs, and $X$ (kits/week), $Y$ (homemade salads/week), $Z$ (ingredient price multiplier) are independent **uniform** random variables defined by the sliders.

    ### Per-salad ingredient cost

    Each ingredient contributes its price divided by the number of salads it covers:

    $$c_{\text{salad}} = \frac{p_{\text{parm}}}{n_{\text{parm}}} + \frac{p_{\text{oil}}}{n_{\text{oil}}} + \frac{p_{\text{anch}}}{n_{\text{anch}}} + \frac{p_{\text{garlic}}}{n_{\text{garlic}}} + \frac{p_{\text{crouton}}}{n_{\text{crouton}}} + \frac{p_{\text{lettuce}}}{n_{\text{lettuce}}} + \frac{p_{\text{lemon}}}{n_{\text{lemon}}} + \frac{p_{\text{egg}}}{n_{\text{eggs}}} + \frac{p_{\text{chicken}}}{n_{\text{chicken}}}$$

    ### Savings distribution

    Weekly savings $S = C_{\text{kit}} - C_{\text{home}}$ is computed via 200,000 Monte Carlo draws from the uniform input ranges. Positive savings mean homemade is cheaper. The histogram shows the full distribution; the cumulative chart shows how costs diverge over time with inflation.
    """)
    return


if __name__ == "__main__":
    app.run()
