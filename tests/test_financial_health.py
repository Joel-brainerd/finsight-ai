from app.services.financial_health import ( 
    score_roe,
    score_liquidity,
    score_debt,
    score_growth_rate,
    calculate_growth_score,
    score_risk,
    calculate_financial_health_score,
    classify_financial_health,
    analyze_company_financial_health
)
def test_roe_below_zero():
    assert score_roe(-5) == 0
def test_roe_between_zero_and_five():
    assert score_roe(3) == 20
def test_roe_between_five_and_ten():
    assert score_roe(8) == 40
def test_roe_between_ten_and_fifteen():
    assert score_roe(12) == 60
def test_roe_between_fifteen_and_twenty():
    assert score_roe(18) == 80
def test_roe_above_twenty():
    assert score_roe(25) == 100
def test_liquidity_below_half():
    assert score_liquidity(0.3) == 0
def test_liquidity_between_half_and_one():
    assert score_liquidity(0.7) == 20
def test_liquidity_between_one_and_one_half():
    assert score_liquidity(1.2) == 40
def test_liquidity_between_one_half_and_two():
    assert score_liquidity(1.7) == 60
def test_liquidity_between_two_and_three():
    assert score_liquidity(2.5) == 80
def test_liquidity_above_three():
    assert score_liquidity(3.5) == 100
def test_debt_above_two():
    assert score_debt(2.5) == 0
def test_debt_between_one_half_and_two():
    assert score_debt(1.7) == 20
def test_debt_between_one_and_one_half():
    assert score_debt(1.2) == 40
def test_debt_between_half_and_one():
    assert score_debt(0.7) == 60
def test_debt_between_point_two_and_half():
    assert score_debt(0.4) == 80
def test_debt_below_point_two():
    assert score_debt(0.1) == 100
def test_growth_negative():
    assert score_growth_rate(-5) == 0
def test_growth_between_zero_and_five():
    assert score_growth_rate(3) == 20
def test_growth_between_five_and_ten():
    assert score_growth_rate(8) == 40
def test_growth_between_ten_and_fifteen():
    assert score_growth_rate(12) == 60
def test_growth_between_fifteen_and_twenty():
    assert score_growth_rate(18) == 80
def test_growth_above_twenty():
    assert score_growth_rate(25) == 100
def test_calculate_growth_score():
    result = calculate_growth_score(8, 17, 22)
    assert abs(result - 73.3333333333) < 0.000001
def test_risk_above_sixty():
    assert score_risk(70) == 0
def test_risk_between_forty_five_and_sixty():
    assert score_risk(50) == 20
def test_risk_between_thirty_and_forty_five():
    assert score_risk(35) == 40
def test_risk_between_twenty_and_thirty():
    assert score_risk(25) == 60
def test_risk_between_ten_and_twenty():
    assert score_risk(15) == 80
def test_risk_below_ten():
    assert score_risk(5) == 100
def test_calculate_financial_health_score():
    result = calculate_financial_health_score(
        90, 70, 80, 60, 40
    )
    assert result == 70.5
def test_financial_health_all_scores_hundred():
    result = calculate_financial_health_score(
        100, 100, 100, 100, 100
    )
    assert result == 100
def test_financial_health_all_scores_zero():
    result = calculate_financial_health_score(
        0, 0, 0, 0, 0
    )
    assert result == 0
def test_classification_strong():
    assert classify_financial_health(85) == "Strong"
def test_classification_good():
    assert classify_financial_health(70) == "Good"
def test_classification_moderate():
    assert classify_financial_health(50) == "Moderate"
def test_classification_weak():
    assert classify_financial_health(30) == "Weak"
def test_classification_poor():
    assert classify_financial_health(10) == "Poor"
def test_analyze_company_financial_health():
    result = analyze_company_financial_health(
        roe=18,
        current_ratio=2.5,
        debt_to_equity=0.4,
        revenue_growth=8,
        profit_growth=17,
        revenue_cagr=22,
        annualised_volatility=35
    )
    assert result["profitability_score"] == 80
    assert result["liquidity_score"] == 80
    assert result["debt_score"] == 80
    assert result["growth_score"] == 73.33
    assert result["risk_score"] == 40
    assert result["financial_health_score"] == 72.67
    assert result["classification"] == "Good"