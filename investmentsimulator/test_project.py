import pytest
import project

def test_calculate_year_cash_flow():
    assert round(project.calculate_year_cash_flow(150000, 0.04, 100000, 0.9, 0.05, 0.01, 0.04, 5)) == 283

def test_calculate_year_profit():
    assert round(project.calculate_year_profit(200000, 0.025, 0.05, 85000, 0.98, 0.07, 0.02, 0.04, 10)) == 6653

def test_calculate_year_expense():
    assert round(project.calculate_year_expense(200000, 0.84, 0.04, 0.02, 0.04, 15)) == 13924

def test_calculate_year_revenue():
    assert round(project.calculate_year_revenue(100000, 0.05, 0.06)) == 11000

def test_calculate_year_operating_expense():
    assert round(project.calculate_year_operating_expense(0.01, 1000000, 0.03, 5)) == 11593
    assert round(project.calculate_year_operating_expense(0.07, 200000, 0.05, 20)) == 37146
