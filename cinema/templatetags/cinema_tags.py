from django import template

register = template.Library()

@register.filter
def make_range(value):
    """Convert integer to range for template iteration"""
    try:
        return range(int(value))
    except (ValueError, TypeError):
        return range(0)

@register.filter
def split(value, delimiter):
    """Split string by delimiter"""
    return value.split(delimiter)
