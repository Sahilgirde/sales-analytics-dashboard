"""
services/chat_bot.py
--------------------
A heuristic-based NLP engine that parses user questions and queries
the Pandas DataFrame to provide conversational answers without needing
an external LLM API.
"""

import pandas as pd
import re
from difflib import get_close_matches

def process_chat_query(df: pd.DataFrame, query: str) -> str:
    """
    Parse a natural language query and compute the answer using the dataframe.
    Uses difflib for fuzzy keyword matching to handle typos.
    """
    if df.empty:
        return "The dataset is empty. I cannot perform any analysis."

    query_lower = query.lower().strip()
    
    # Define possible intents
    intents = [
        "total revenue", "total sales",
        "total profit", "overall profit",
        "top product", "best selling product", "highest selling",
        "total orders", "how many orders",
        "average order value", "aov", "average sales"
    ]
    
    # Try to find a fuzzy match for the user's query against our intents
    # We split the user query into bigrams/trigrams or just match the whole string
    # A simple approach: check if any intent is closely matched by a substring in the query
    
    matched_intent = None
    for intent in intents:
        if intent in query_lower:
            matched_intent = intent
            break
            
    # If no exact substring match, try fuzzy matching words
    if not matched_intent:
        words = query_lower.split()
        for i in range(len(words)-1):
            bigram = f"{words[i]} {words[i+1]}"
            matches = get_close_matches(bigram, intents, n=1, cutoff=0.7)
            if matches:
                matched_intent = matches[0]
                break

    # Route based on matched intent
    if matched_intent in ["total revenue", "total sales"]:
        total = df["revenue"].sum()
        return f"The total revenue across all records is ₹{total:,.2f}."

    if matched_intent in ["total profit", "overall profit"]:
        if "profit" in df.columns:
            total = df["profit"].sum()
            return f"The total profit is ₹{total:,.2f}."
        return "Profit data is not available in this dataset."

    if matched_intent in ["top product", "best selling product", "highest selling"]:
        if "product_name" in df.columns and "quantity" in df.columns:
            top_prod = df.groupby("product_name")["quantity"].sum().idxmax()
            qty = df.groupby("product_name")["quantity"].sum().max()
            return f"The best-selling item is '{top_prod}' with {qty:,} units sold."
        return "I cannot determine the top product because product names or quantities are missing."

    if matched_intent in ["total orders", "how many orders"]:
        orders = df["order_id"].nunique()
        return f"There are a total of {orders:,} unique orders in the dataset."

    if matched_intent in ["average order value", "aov", "average sales"]:
        revenue = df["revenue"].sum()
        orders = df["order_id"].nunique()
        aov = revenue / orders if orders > 0 else 0
        return f"The Average Order Value (AOV) is ₹{aov:,.2f}."

    # Rule 6: Region-specific queries (e.g. "revenue in mumbai")
    if "in " in query_lower:
        # Extract the word after "in"
        match = re.search(r"in\s+([a-z]+)", query_lower)
        if match and "region" in df.columns:
            region = match.group(1).title()
            region_df = df[df["region"].str.title() == region]
            if not region_df.empty:
                rev = region_df["revenue"].sum()
                return f"The total revenue in {region} is ₹{rev:,.2f}."

    # Rule 7: General greeting
    if any(greet in query_lower for greet in ["hi", "hello", "hey", "help"]):
        return "System Online. Try asking for 'total revenue', 'top product', 'total orders', or 'average order value'."

    # Fallback
    return "ERR: Intent not recognized. Please ask about revenue, products, orders, or averages."
