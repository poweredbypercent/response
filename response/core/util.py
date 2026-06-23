import bleach
import bleach_whitelist
from bleach.css_sanitizer import CSSSanitizer
from django.conf import settings
from rest_framework.pagination import PageNumberPagination


def _normalize_bleach_args(tags, attributes, styles):
    normalized_tags = set(tags)
    normalized_styles = set(styles)
    if isinstance(attributes, dict):
        normalized_attributes = {
            tag: set(attrs) if isinstance(attrs, (list, tuple, set)) else attrs
            for tag, attrs in attributes.items()
        }
    else:
        normalized_attributes = attributes
    return normalized_tags, normalized_attributes, normalized_styles


def _bleach_clean_kwargs(tags, attributes, styles):
    normalized_tags, normalized_attributes, normalized_styles = _normalize_bleach_args(
        tags, attributes, styles
    )
    kwargs = {
        "tags": normalized_tags,
        "attributes": normalized_attributes,
    }
    if normalized_styles:
        kwargs["css_sanitizer"] = CSSSanitizer(
            allowed_css_properties=normalized_styles
        )
    return kwargs


def sanitize(string):
    # bleach doesn't handle None so let's not pass it
    if string and getattr(settings, "RESPONSE_SANITIZE_USER_INPUT", True):
        return bleach.clean(
            string,
            **_bleach_clean_kwargs(
                bleach_whitelist.markdown_tags,
                bleach_whitelist.markdown_attrs,
                bleach_whitelist.all_styles,
            ),
        )

    return string


class LargeResultsSetPagination(PageNumberPagination):
    page_size = 500
    max_page_size = 1000
    page_size_query_param = "page_size"
