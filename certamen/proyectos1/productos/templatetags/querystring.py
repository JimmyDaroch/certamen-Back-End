from urllib.parse import urlencode

from django import template

register = template.Library()


@register.simple_tag
def query_transform(request, **kwargs):
    """Return encoded query string with updated GET parameters.

    Usage in template:
      {% load querystring %}
      <a href="{% query_transform request page=2 %}">Page 2</a>

    Passing a value of None or empty string removes the parameter.
    """
    updated = request.GET.copy()
    for k, v in kwargs.items():
        if v is None or v == '':
            # remove the key if present
            try:
                updated.pop(k)
            except Exception:
                pass
        else:
            updated[k] = str(v)

    qs = updated.urlencode()
    return f'?{qs}' if qs else ''
