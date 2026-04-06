"""
README Templates Package
Provides templates for README generation
"""

from .default_template import DefaultTemplate
from .minimal_template import MinimalTemplate
from .detailed_template import DetailedTemplate

__all__ = [
    'DefaultTemplate',
    'MinimalTemplate',
    'DetailedTemplate',
]
