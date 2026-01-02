#!/usr/bin/env python3
"""
Investment Portfolio Analyzer
Analyze your portfolio performance, risk metrics, and allocation
"""

import json
from datetime import datetime
from typing import Dict, List, Tuple


class PortfolioAnalyzer:
    def __init__(self):
        self.holdings = []
        self.transactions = []
    
    def add_holding(self, ticker: str, shares: float, avg_cost: float, current_price: float):
        """Add a stock/asset holding to the portfolio"""
        holding = {
            'ticker': ticker,
            'shares': shares,
            'avg_cost': avg_cost,
            'current_price': current_price,
            'total_cost': shares * avg_cost,
            'current_value': shares * current_price,
            'gain_loss': (current_price - avg_cost) * shares,
            'gain_loss_pct': ((current_price - avg_cost) / avg_cost) * 100
        }
        self.holdings.append(holding)
        return holding
    
    def get_total_value(self) -> float:
        """Calculate total portfolio value"""
        return sum(h['current_value'] for h in self.holdings)
    
    def get_total_cost(self) -> float:
        """Calculate total portfolio cost basis"""
        return sum(h['total_cost'] for h in self.holdings)
    
    def get_total_gain_loss(self) -> Tuple[float, float]:
        """Get total gain/loss in dollars and percentage"""
        total_gain = sum(h['gain_loss'] for h in self.holdings)
        total_cost = self.get_total_cost()
        total_gain_pct = (total_gain / total_cost * 100) if total_cost > 0 else 0
        return total_gain, total_gain_pct
    
    def get_allocation(self) -> Dict[str, float]:
        """Calculate portfolio allocation by ticker"""
        total_value = self.get_total_value()
        if total_value == 0:
            return {}
        
        allocation = {}
        for holding in self.holdings:
            allocation[holding['ticker']] = (holding['current_value'] / total_value) * 100
        return allocation
    
    def print_summary(self):
        """Print portfolio summary"""
        print("\n" + "="*60)
        print("PORTFOLIO SUMMARY")
        print("="*60)
        
        total_value = self.get_total_value()
        total_cost = self.get_total_cost()
        total_gain, total_gain_pct = self.get_total_gain_loss()
        
        print(f"\nTotal Portfolio Value: ${total_value:,.2f}")
        print(f"Total Cost Basis:      ${total_cost:,.2f}")
        print(f"Total Gain/Loss:       ${total_gain:,.2f} ({total_gain_pct:+.2f}%)")
        
        print("\n" + "-"*60)
        print("HOLDINGS")
        print("-"*60)
        print(f"{'Ticker':<10} {'Shares':<10} {'Avg Cost':<12} {'Current':<12} {'Value':<15} {'G/L %':<10}")
        print("-"*60)
        
        for h in sorted(self.holdings, key=lambda x: x['current_value'], reverse=True):
            print(f"{h['ticker']:<10} {h['shares']:<10.2f} "
                  f"${h['avg_cost']:<11.2f} ${h['current_price']:<11.2f} "
                  f"${h['current_value']:<14,.2f} {h['gain_loss_pct']:+.2f}%")
        
        print("\n" + "-"*60)
        print("ALLOCATION")
        print("-"*60)
        
        allocation = self.get_allocation()
        for ticker, pct in sorted(allocation.items(), key=lambda x: x[1], reverse=True):
            bar_length = int(pct / 2)
            bar = "█" * bar_length
            print(f"{ticker:<10} {pct:>6.2f}% {bar}")
        
        print("="*60 + "\n")
    
    def save_to_file(self, filename: str = "portfolio.json"):
        """Save portfolio to JSON file"""
        data = {
            'date': datetime.now().isoformat(),
            'holdings': self.holdings,
            'total_value': self.get_total_value(),
            'total_cost': self.get_total_cost()
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"Portfolio saved to {filename}")
    
    def load_from_file(self, filename: str = "portfolio.json"):
        """Load portfolio from JSON file"""
        with open(filename, 'r') as f:
            data = json.load(f)
        self.holdings = data['holdings']
        print(f"Portfolio loaded from {filename}")


def main():
    """Example usage"""
    portfolio = PortfolioAnalyzer()
    
    # Example holdings - replace with your actual data
    portfolio.add_holding('AAPL', 50, 150.00, 185.50)
    portfolio.add_holding('MSFT', 30, 280.00, 410.25)
    portfolio.add_holding('GOOGL', 20, 125.00, 142.80)
    portfolio.add_holding('NVDA', 15, 450.00, 875.30)
    portfolio.add_holding('VOO', 40, 380.00, 485.60)
    
    # Display summary
    portfolio.print_summary()
    
    # Save to file
    portfolio.save_to_file()


if __name__ == "__main__":
    main()
