"""
Sentiment Analysis Engine
Uses the existing VADER model from model_pickle
"""

import pickle
from text_processor import clean


class SentimentAnalyzer:
    """Wrapper for VADER sentiment model"""
    
    def __init__(self, model_path='model_pickle'):
        """Load the pre-trained VADER model"""
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
    
    def analyze_comments(self, comments):
        """
        Analyze a list of comments and categorize by sentiment
        
        Args:
            comments: List of comment strings
            
        Returns:
            dict with 'positive', 'negative', 'neutral' lists and counts
        """
        # Clean all comments
        cleaned_comments = [clean(comment) for comment in comments]
        
        # Categorize by sentiment
        positive = []
        negative = []
        neutral = []
        
        for i, cleaned_comment in enumerate(cleaned_comments):
            try:
                # Get sentiment score using VADER
                score = self.model.polarity_scores(cleaned_comment)['compound']
                
                # Categorize based on score
                if score > 0:
                    positive.append(comments[i])
                elif score < 0:
                    negative.append(comments[i])
                else:
                    neutral.append(comments[i])
            except Exception:
                # If analysis fails, treat as neutral
                neutral.append(comments[i])
        
        total_count = len(comments)
        brand_score = round(((len(positive) + len(neutral)) / total_count) * 100, 1) if total_count > 0 else 0
        brand_recommendation = (
            "Excellent for Brand Collaboration! 🌟" if brand_score > 80
            else "Needs Improvement for Promotions ⚠️"
        )

        return {
            'positive': positive,
            'negative': negative,
            'neutral': neutral,
            'counts': {
                'positive': len(positive),
                'negative': len(negative),
                'neutral': len(neutral),
                'total': total_count
            },
            'brand_score': brand_score,
            'brand_recommendation': brand_recommendation
        }
