import bleach
import markdown2
from django import template
from django.conf import settings

from response.core.util import _bleach_clean_kwargs

register = template.Library()


@register.filter
def markdown_filter(text):
    text = markdown2.markdown(text)
    html = bleach.clean(
        text,
        **_bleach_clean_kwargs(
            settings.MARKDOWN_FILTER_WHITELIST_TAGS,
            settings.MARKDOWN_FILTER_WHITELIST_ATTRIBUTES,
            settings.MARKDOWN_FILTER_WHITELIST_STYLES,
        ),
    )
    return bleach.linkify(html)
