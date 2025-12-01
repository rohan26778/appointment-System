from django import template
register = template.Library()

@register.filter
def to_range(start, end):
    return range(start, end)

@register.filter
def split_by(value, delimiter):
    return value.split(delimiter)

