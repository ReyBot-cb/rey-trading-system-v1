#!/usr/bin/env python3
"""
BTC Arbitrage Analysis Report
Analyzing 5-min vs 15-min BTC markets on Polymarket for CEX lag arbitrage
Bankroll: $30 USD
"""

import json
import urllib.request

def main():
    print("BTC ARBITRAGE FEASIBILITY ANALYSIS")
    print("=" * 50)
    print("Strategy: CEX lag arbitrage vs Polymarket odds")
    print("Bankroll: $30 USD")
    print("Focus: 5-min vs 15-min BTC prediction markets")
    print()

    try:
        # Fetch current Polymarket data
        print("📊 Fetching Polymarket data...")
        url = "https://gamma-api.polymarket.com/events?active=true&closed=false&limit=200"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
        
        # Analyze BTC trading markets
        btc_trading_markets = []
        
        for event in data:
            title = event.get('title', '').upper()
            
            # Filter for BTC markets with time intervals
            if any(term in title for term in ['BTC', 'BITCOIN']):
                if any(interval in title for interval in ['5 MIN', '5MIN', '15 MIN', '15MIN']):
                    
                    for market in event.get('markets', []):
                        try:
                            # Parse outcome prices
                            prices_raw = str(market.get('outcomePrices', ''))
                            prices = []
                            
                            # Handle JSON string parsing
                            if prices_raw.startswith('[') and ']' in prices_raw:
                                prices_str = prices_raw.strip('[]"').split('","')
                                for p_str in prices_str:
                                    try:
                                        prices.append(float(p_str.strip('"[] ')))
                                    except ValueError:
                                        continue
                            
                            if len(prices) >= 2:
                                total_price = sum(prices)
                                arbitrage_gap = abs(1.0 - total_price) * 100
                                
                                market_data = {
                                    'title': event.get('title', '')[:60],
                                    'market_type': '5min' if any(x in title for x in ['5MIN', '5 MIN']) else '15min',
                                    'up_price': prices[0] if prices else 0.0,
                                    'down_price': prices[1] if len(prices) > 1 else 0.0,
                                    'total_price': total_price,
                                    'arbitrage_gap_pct': arbitrage_gap,
                                    'timestamp': event.get('timestamp', '')
                                }
                                btc_trading_markets.append(market_data)
                                
                        except Exception:
                            continue

        # Results
        print(f"📈 Found {len(btc_trading_markets)} BTC trading markets")
        
        # Filter significant opportunities
        significant_opportunities = [m for m in btc_trading_markets if m['arbitrage_gap_pct'] > 0.3]
        
        if significant_opportunities:
            print("\n🎯 SIGNIFICANT ARBITRAGE OPPORTUNITIES:")
            print("-" * 60)
            
            for market in sorted(significant_opportunities, key=lambda x: x['arbitrage_gap_pct'], reverse=True)[:5]:
                print(f"Market: {market['title']}")
                print(f"Type: {market['market_type']} interval")
                print(f"Prices: UP=${market['up_price']:.3f} DOWN=${market['down_price']:.3f}")
                print(f"Total: ${market['total_price']:.3f} (Arbitrage: {market['arbitrage_gap_pct']:.2f}%)")
                print()
            
            # Bankroll analysis
            print("💰 BANKROLL ANALYSIS ($30 USD):")
            print("-" * 30)
            
            best_gap = max([m['arbitrage_gap_pct'] for m in significant_opportunities])
            avg_gap = sum([m['arbitrage_gap_pct'] for m in significant_opportunities]) / len(significant_opportunities)
            
            print(f"Maximum observed gap: {best_gap:.2f}%")
            print(f"Average gap: {avg_gap:.2f}%")
            
            # Minimum viable sizing
            min_trade = 1.0  # Minimum trade size
            max_positions = 5  # Risk management
            position_size = 30.0 / max_positions  # Diversified approach
            
            print(f"\nPosition sizing strategy:")
            print(f"Max concurrent positions: {max_positions}")
            print(f"Position size per trade: ${position_size:.2f}")
            
            # ROI projections
            if avg_gap > 0.0:
                potential_profit = position_size * (avg_gap / 100)
                
                print(f"\n🚀 PROFITABILITY PROJECTIONS:")
                print(f"Average profit per trade: ${potential_profit:.3f}")
                
                # Calculate daily trading frequency
                if any(m['market_type'] == '5min' for m in significant_opportunities):
                    daily_trades = 12 * 24  # 5-min intervals
                    daily_profit = daily_trades * potential_profit
                    print(f"5-min markets - Daily profit: ${daily_profit:.2f}")
                    print(f"Daily ROI: {(daily_profit/30.0*100):.2f}%")
                
                if any(m['market_type'] == '15min' for m in significant_opportunities):
                    daily_trades = 4 * 24   # 15-min intervals
                    daily_profit = daily_trades * potential_profit
                    print(f"15-min markets - Daily profit: ${daily_profit:.2f}")
                    print(f"Daily ROI: {(daily_profit/30.0*100):.2f}%")
                
                # Feasibility check
                print("\n✅ FEASIBILITY VERDICT:")
                
                print(f"\n$30 Bankroll Assessment:")
                print(f"Minimum gap required: 0.15%")
                print(f"Observed average gap: {avg_gap:.2f}%")
                print(f"Minimum position: ${min_trade}")
                print(f"Available positions: {max_positions}")
                
                if avg_gap >= 0.15 and position_size >= min_trade:
                    print("\n✅ MINIMUM VIABLE: YES")
                    print("- Gap size sufficient for profitability")
                    print("- Bankroll allows diversification")
                    print("- Risk management possible")
                else:
                    print("\n❌ MINIMUM VIABLE: NO")
                    print("- Gap too small or bankroll too limited")
                    
        else:
            print("\n⚠️  UNFAVORABLE CONDITIONS:")
            print("No significant arbitrage opportunities detected (>0.3% gap)")
            
            # Check historical data
            print("\n🔍 Checking recent market activity...")
            hist_url = "https://gamma-api.polymarket.com/events?active=false&closed=true&limit=50"
            
            try:
                hist_req = urllib.request.Request(hist_url, headers=headers)
                with urllib.request.urlopen(hist_req) as response:
                    hist_data = json.loads(response.read().decode('utf-8'))
                
                btc_historical = []
                for event in hist_data:
                    title = event.get('title', '').upper()
                    if 'BTC' in title and any(interval in title for interval in ['5MIN', '15MIN']):
                        btc_historical.append(title)
                
                print(f"Recent BTC markets: {len(btc_historical)} closed in last batches")
                print("This suggests markets exist but may be currently efficient")
                
            except Exception:
                print("Historical data unavailable")
    
    print("\n" + "=" * 50)
    print("KEY INSIGHTS:")
    print("1. Strategy requires constant monitoring")
    print("2. Success depends on market inefficiency persistence")
    print("3. $30 allows limited diversification")
    print("4. Higher frequency (5-min) > 15-min for $30 bankroll")
    print("5. Risk management critical with small bankroll")

if __name__ == "__main__":
    main()
"