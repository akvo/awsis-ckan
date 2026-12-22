"""Validators for AWSIS dataset fields."""

import datetime
import re

from ckan.plugins import toolkit

from ckanext.awsis.dataset_form import YEAR_OF_PUBLICATION_MIN


def year_of_publication(value):
    """Accept a 4-digit year from YEAR_OF_PUBLICATION_MIN to this year.

    Empty values become None so the field stays optional. Returns the year
    as a string, e.g. '2024'.
    """
    if value is None or str(value).strip() == '':
        return None
    value = str(value).strip()
    max_year = datetime.date.today().year
    if not re.fullmatch(r'\d{4}', value) or not (
        YEAR_OF_PUBLICATION_MIN <= int(value) <= max_year
    ):
        raise toolkit.Invalid(
            toolkit._(
                'Year must be a 4-digit year between {min} and {max}'
            ).format(min=YEAR_OF_PUBLICATION_MIN, max=max_year)
        )
    return value


def public_if_no_organization(key, data, errors, context):
    """Make a dataset public when its organization is being cleared.

    CKAN keeps the stored "private" flag when the form leaves Visibility
    out (it is disabled once "No Organization" is chosen), so a private
    dataset moved out of its organization would stay private and be
    visible to sysadmins only.
    """
    owner_org = data.get(('owner_org',))
    if owner_org is not None and not owner_org:
        data[('private',)] = False
