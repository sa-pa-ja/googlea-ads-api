"""Validation utilities for Google Ads API."""

import re
from datetime import datetime
from typing import Optional


def validate_customer_id(customer_id: str) -> str:
    """
    Validate and format Google Ads customer ID.
    
    Args:
        customer_id: Customer ID with or without hyphens.
        
    Returns:
        Formatted customer ID without hyphens.
        
    Raises:
        ValueError: If customer ID format is invalid.
    """
    # Remove hyphens if present
    cleaned_id = customer_id.replace("-", "")
    
    # Check if it's 10 digits
    if not re.match(r"^\d{10}$", cleaned_id):
        raise ValueError(
            f"Invalid customer ID: {customer_id}. "
            "Must be 10 digits (with or without hyphens)."
        )
    
    return cleaned_id


def validate_date_format(date_str: str, date_format: str = "%Y-%m-%d") -> bool:
    """
    Validate date string format.
    
    Args:
        date_str: Date string to validate.
        date_format: Expected date format (default: YYYY-MM-DD).
        
    Returns:
        True if valid, False otherwise.
    """
    try:
        datetime.strptime(date_str, date_format)
        return True
    except ValueError:
        return False


def format_micros_to_currency(micros: int, decimals: int = 2) -> float:
    """
    Convert micros to currency amount.
    
    Args:
        micros: Amount in micros (1,000,000 = 1 unit).
        decimals: Number of decimal places.
        
    Returns:
        Formatted currency amount.
    """
    return round(micros / 1_000_000, decimals)


def format_currency_to_micros(amount: float) -> int:
    """
    Convert currency amount to micros.
    
    Args:
        amount: Currency amount.
        
    Returns:
        Amount in micros.
    """
    return int(amount * 1_000_000)


def sanitize_query(query: str) -> str:
    """
    Sanitize GAQL query string.
    
    Args:
        query: GAQL query string.
        
    Returns:
        Sanitized query with normalized whitespace.
    """
    # Remove extra whitespace and newlines
    lines = [line.strip() for line in query.split("\n")]
    return " ".join(line for line in lines if line)
