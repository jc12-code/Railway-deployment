from dataclasses import dataclass
from typing import Dict, Any
import json

@dataclass
class Recommendation:
    recommend_buy: bool
    nudge_message: str
    hold_message: str = "Holding gold may give better benefits than selling now."
    details: Dict[str, Any] = None

class RecommendationEngine:
    def __init__(self, current_price: float, trend_pct: float):
        self.current_price = current_price
        self.trend_pct = trend_pct  # Positive if upward trend
    
    def evaluate(self, portfolio: Dict[str, float]) -> Recommendation:
        growth_potential = self.trend_pct > 0 and portfolio['progress_pct'] < 100
        nudge = "Buy More Gold" if growth_potential else None
        details = {
            'current_price': self.current_price,
            'trend_pct': self.trend_pct,
            'portfolio_progress': portfolio['progress_pct']
        }
        return Recommendation(growth_potential, nudge or "", details=details)