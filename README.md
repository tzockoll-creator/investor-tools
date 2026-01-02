# Investment Tools 📈

Python scripts for investment analysis and portfolio management.

## Features

### Portfolio Analyzer (`portfolio_analyzer.py`)
- Track multiple stock/ETF holdings
- Calculate total portfolio value and cost basis
- Show gain/loss for each position
- Visualize portfolio allocation
- Save/load portfolio data to JSON

## Quick Start

```bash
# Run the portfolio analyzer
python3 portfolio_analyzer.py
```

## Usage

### Basic Example

```python
from portfolio_analyzer import PortfolioAnalyzer

# Create portfolio
portfolio = PortfolioAnalyzer()

# Add holdings (ticker, shares, avg_cost, current_price)
portfolio.add_holding('AAPL', 50, 150.00, 185.50)
portfolio.add_holding('MSFT', 30, 280.00, 410.25)
portfolio.add_holding('VOO', 40, 380.00, 485.60)

# Display summary
portfolio.print_summary()

# Save portfolio
portfolio.save_to_file('my_portfolio.json')
```

### Customize Your Portfolio

Edit the `main()` function in `portfolio_analyzer.py` to add your actual holdings:

```python
portfolio.add_holding('TICKER', shares, avg_cost_per_share, current_price)
```

## Metrics Calculated

- **Total Portfolio Value**: Current market value of all holdings
- **Total Cost Basis**: Total amount invested
- **Gain/Loss**: Profit or loss ($ and %)
- **Allocation**: Percentage of portfolio in each position

## Future Enhancements

- [ ] Fetch live stock prices from API
- [ ] Calculate Sharpe ratio and other risk metrics
- [ ] Track dividend income
- [ ] Generate performance charts
- [ ] Support crypto holdings
- [ ] Tax loss harvesting analysis

## Requirements

- Python 3.6+
- No external dependencies required for basic functionality

## License

MIT License - Feel free to modify and use!
