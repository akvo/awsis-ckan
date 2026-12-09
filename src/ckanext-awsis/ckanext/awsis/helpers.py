"""Template helper functions for AWSIS theme."""

import datetime
import logging

from ckan.plugins import toolkit

from ckanext.awsis.dataset_form import (
    DEFAULT_LICENSE_ID,
    HIDDEN_FIELDS,
    YEAR_OF_PUBLICATION_MIN,
)
from ckanext.awsis.vocabularies import (
    THEMATIC_AREA,
    TYPE_OF_RESOURCE,
    thematic_area_list,
    type_of_resource_list,
)

log = logging.getLogger(__name__)


def get_stats():
    """Get statistics for the portal.

    Returns:
        dict: Statistics including dataset count, organization count,
              resource count, and group count.
    """
    try:
        # Get dataset count
        dataset_count = toolkit.get_action('package_search')({}, {'rows': 0})[
            'count'
        ]

        # Get organization count
        org_list = toolkit.get_action('organization_list')({}, {})
        org_count = len(org_list)

        # Get group count
        group_list = toolkit.get_action('group_list')({}, {})
        group_count = len(group_list)

        # Estimate resource count (get from recent packages)
        resource_count = 0
        try:
            result = toolkit.get_action('package_search')(
                {}, {'rows': 100, 'include_private': False}
            )
            for pkg in result.get('results', []):
                resource_count += len(pkg.get('resources', []))
        except Exception:
            resource_count = 0

        return {
            'datasets': dataset_count,
            'organizations': org_count,
            'groups': group_count,
            'resources': resource_count,
        }
    except Exception as e:
        log.warning(f'Error getting stats: {e}')
        return {
            'datasets': 0,
            'organizations': 0,
            'groups': 0,
            'resources': 0,
        }


def get_featured_datasets(limit=6):
    """Get featured/recent datasets for the homepage carousel.

    Args:
        limit: Maximum number of datasets to return.

    Returns:
        list: List of dataset dictionaries.
    """
    try:
        result = toolkit.get_action('package_search')(
            {},
            {
                'rows': limit,
                'sort': 'metadata_modified desc',
                'include_private': False,
            },
        )
        return result.get('results', [])
    except Exception as e:
        log.warning(f'Error getting featured datasets: {e}')
        return []


def get_recent_datasets(limit=5):
    """Get most recently updated datasets.

    Args:
        limit: Maximum number of datasets to return.

    Returns:
        list: List of dataset dictionaries.
    """
    try:
        result = toolkit.get_action('package_search')(
            {},
            {
                'rows': limit,
                'sort': 'metadata_modified desc',
                'include_private': False,
            },
        )
        return result.get('results', [])
    except Exception as e:
        log.warning(f'Error getting recent datasets: {e}')
        return []


# Display name, card copy and Heroicons (outline) path for each Thematic
# Area option
_THEMATIC_AREA_CARDS = {
    'WaSH': {
        'title': 'Water, sanitation and hygiene (WaSH)',
        'description': (
            'Drinking water, sanitation, health and hygiene, including '
            'menstrual health.'
        ),
        'icon': (
            'M9.75 3.104v5.714a2.25 2.25 0 01-.659 1.591L5 14.5M9.75 3.104c'
            '-.251.023-.501.05-.75.082m.75-.082a24.301 24.301 0 014.5 0m0 '
            '0v5.714c0 .597.237 1.17.659 1.591L19.8 15.3M14.25 3.104c.251.023'
            '.501.05.75.082M19.8 15.3l-1.57.393A9.065 9.065 0 0112 15a9.065 '
            '9.065 0 00-6.23-.693L5 14.5m14.8.8l1.402 1.402c1.232 1.232.65 '
            '3.318-1.067 3.611A48.309 48.309 0 0112 21c-2.773 0-5.491-.235'
            '-8.135-.687-1.718-.293-2.3-2.379-1.067-3.61L5 14.5'
        ),
    },
    'Economic security': {
        'title': 'Economic security',
        'description': 'Agriculture and alternative livelihoods.',
        'icon': (
            'M15 8.25H9m6 3H9m3 6l-3-3h1.5a3 3 0 100-6M21 12a9 9 0 11-18 0 '
            '9 9 0 0118 0z'
        ),
    },
    'Water resource management': {
        'title': 'Water resource management',
        'description': (
            'Water conservation models and their long-term sustainability.'
        ),
        'icon': (
            'M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 '
            '0l3.181 3.183a8.25 8.25 0 0013.803-3.7M4.031 9.865a8.25 8.25 0 '
            '0113.803-3.7l3.181 3.182m0-4.991v4.99'
        ),
    },
    'Community ownership': {
        'title': 'Community ownership',
        'description': (
            'Communities leading the planning, management and upkeep of '
            'their own water sources.'
        ),
        'icon': (
            'M18 18.72a9.094 9.094 0 003.741-.479 3 3 0 00-4.682-2.72m.94 '
            '3.198l.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0112 '
            '21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 016 18.719m12 '
            '0a5.971 5.971 0 00-.941-3.197m0 0A5.995 5.995 0 0012 12.75a5.995'
            ' 5.995 0 00-5.058 2.772m0 0a3 3 0 00-4.681 2.72 8.986 8.986 0 '
            '003.74.477m.94-3.197a5.971 5.971 0 00-.94 3.197M15 6.75a3 3 0 '
            '11-6 0 3 3 0 016 0zm6 3a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 '
            '0zm-13.5 0a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0z'
        ),
    },
    'Partnerships for scale': {
        'title': 'Partnerships for scale',
        'description': (
            'Working with partners to bring approaches that work to more '
            'communities across the region.'
        ),
        'icon': (
            'M13.19 8.688a4.5 4.5 0 011.242 7.244l-4.5 4.5a4.5 4.5 0 '
            '01-6.364-6.364l1.757-1.757m13.35-.622l1.757-1.757a4.5 4.5 0 '
            '00-6.364-6.364l-4.5 4.5a4.5 4.5 0 001.242 7.244'
        ),
    },
}


def thematic_area_title(name):
    """Display name for a Thematic Area vocabulary tag.

    Args:
        name: Tag name, e.g. 'WaSH'.

    Returns:
        str: Full display name, or the tag name if it has none.
    """
    return _THEMATIC_AREA_CARDS.get(name, {}).get('title', name)


def thematic_area_options():
    """Get Thematic Area options for the dataset form.

    Returns:
        list: (tag name, display name) tuples in vocabulary order.
    """
    return [(name, thematic_area_title(name)) for name in thematic_area_list]


def get_thematic_areas():
    """Get Thematic Area cards for the homepage.

    Returns:
        list: One dictionary per vocabulary option, in vocabulary order,
              with title, description, icon (SVG path) and link.
    """
    cards = []
    for name in thematic_area_list:
        card = _THEMATIC_AREA_CARDS.get(name, {})
        cards.append(
            {
                'title': card.get('title', name),
                'description': card.get('description', ''),
                'icon': card.get('icon'),
                'link': toolkit.url_for(
                    'dataset.search', **{f'vocab_{THEMATIC_AREA}': name}
                ),
            }
        )
    return cards


# Card copy and Heroicons (outline) path for each Type of Resource option
_RESOURCE_TYPE_CARDS = {
    'Case study': {
        'description': (
            'Documented experiences and lessons learned from water security '
            'interventions on the ground.'
        ),
        'icon': (
            'M12 18v-5.25m0 0a6.01 6.01 0 001.5-.189m-1.5.189a6.01 6.01 0 '
            '01-1.5-.189m3.75 7.478a12.06 12.06 0 01-4.5 0m3.75 2.383a14.406 '
            '14.406 0 01-3 0M14.25 18v-.192c0-.983.658-1.823 1.508-2.316a7.5 '
            '7.5 0 10-7.517 0c.85.493 1.509 1.333 1.509 2.316V18'
        ),
    },
    'Blog': {
        'description': (
            'Reflections, updates and stories from members on their water '
            'security work.'
        ),
        'icon': (
            'M16.862 4.487l1.687-1.688a1.875 1.875 0 112.652 2.652L10.582 '
            '16.07a4.5 4.5 0 01-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 '
            '011.13-1.897l8.932-8.931zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 '
            '0 0115.75 21H5.25A2.25 2.25 0 013 18.75V8.25A2.25 2.25 0 015.25 '
            '6H10'
        ),
    },
    'Regional and Thematic Overview': {
        'description': (
            'Syntheses of the state of water security across regions and key '
            'themes.'
        ),
        'icon': (
            'M12 21a9.004 9.004 0 008.716-6.747M12 21a9.004 9.004 0 '
            '01-8.716-6.747M12 21c2.485 0 4.5-4.03 4.5-9S14.485 3 12 3m0 '
            '18c-2.485 0-4.5-4.03-4.5-9S9.515 3 12 3m0 0a8.997 8.997 0 017.843'
            ' 4.582M12 3a8.997 8.997 0 00-7.843 4.582m15.686 0A11.953 11.953 0'
            ' 0112 10.5c-2.998 0-5.74-1.1-7.843-2.918m15.686 0A8.959 8.959 0 '
            '0121 12c0 .778-.099 1.533-.284 2.253m0 0A17.919 17.919 0 0112 '
            '16.5c-3.162 0-6.133-.815-8.716-2.247m0 0A9.015 9.015 0 013 '
            '12c0-1.605.42-3.113 1.157-4.418'
        ),
    },
    'Handbooks and manuals': {
        'description': (
            'Practical guidance and step-by-step references for practitioners.'
        ),
        'icon': (
            'M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 '
            '.512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 '
            '2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 '
            '.512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 '
            '2.292m0-14.25v14.25'
        ),
    },
    'Tools and frameworks': {
        'description': (
            'Methods, models and assessment frameworks to plan and evaluate '
            'water security work.'
        ),
        'icon': (
            'M11.42 15.17L17.25 21A2.652 2.652 0 0021 17.25l-5.877-5.877M11.42'
            ' 15.17l2.496-3.03c.317-.384.74-.626 1.208-.766M11.42 15.17l-4.655'
            ' 5.653a2.548 2.548 0 '
            '11-3.586-3.586l6.837-5.63m5.108-.233c.55-.164 1.163-.188 '
            '1.743-.14a4.5 4.5 0 004.486-6.336l-3.276 3.277a3.004 3.004 0 '
            '01-2.25-2.25l3.276-3.276a4.5 4.5 0 00-6.336 4.486c.091 1.076-.071'
            ' 2.264-.904 2.95l-.102.085m-1.745 1.437L5.909 7.5H4.5L2.25 '
            '3.75l1.5-1.5L7.5 4.5v1.409l4.26 4.26m-1.745 '
            '1.437l1.745-1.437m6.615 8.206L15.75 15.75M4.867 '
            '19.125h.008v.008h-.008v-.008z'
        ),
    },
    'Policy briefs': {
        'description': (
            'Concise, evidence-based recommendations for decision makers.'
        ),
        'icon': (
            'M19.5 14.25v-2.625a3.375 3.375 0 00-3.375-3.375h-1.5A1.125 1.125 '
            '0 0113.5 7.125v-1.5a3.375 3.375 0 00-3.375-3.375H8.25m0 '
            '12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 '
            '1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 '
            '1.125-1.125V11.25a9 9 0 00-9-9z'
        ),
    },
}


def get_resource_types():
    """Get Type of Resource cards for the homepage.

    Returns:
        list: One dictionary per vocabulary option, in vocabulary order,
              with title, description, icon (SVG path) and link.
    """
    cards = []
    for name in type_of_resource_list:
        card = _RESOURCE_TYPE_CARDS.get(name, {})
        cards.append(
            {
                'title': name,
                'description': card.get('description', ''),
                'icon': card.get('icon'),
                'link': toolkit.url_for(
                    'dataset.search', **{f'vocab_{TYPE_OF_RESOURCE}': name}
                ),
            }
        )
    return cards


def hide_dataset_field(name):
    """Whether a dataset form field group is hidden.

    Args:
        name: Field group key in dataset_form.HIDDEN_FIELDS, e.g.
              'maintainer' or 'custom_fields'.

    Returns:
        bool: True when the field group should be hidden.
    """
    return HIDDEN_FIELDS.get(name, False)


def default_license_id():
    """License id preselected on the new dataset form."""
    return DEFAULT_LICENSE_ID


def year_of_publication_options():
    """Years for the Year of Publication dropdown, newest first."""
    current_year = datetime.date.today().year
    return [
        str(year)
        for year in range(current_year, YEAR_OF_PUBLICATION_MIN - 1, -1)
    ]


def current_year():
    """This year as a string, preselected on new datasets."""
    return str(datetime.date.today().year)
