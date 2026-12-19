"""
Custom SQLAlchemy testing requirements for pyro_mysql.

This module provides a custom Requirements class that properly handles
pyro_mysql's behavior in SQLAlchemy's test suite by adding it to the
appropriate exclusion lists for MySQL drivers.

Usage:
    Add this to setup.cfg:

    [sqla_testing]
    requirement_cls = pyro_mysql.testing.requirements:PyroMySQLRequirements
"""

from sqlalchemy.testing import exclusions
from sqlalchemy.testing.exclusions import only_on
from test.requirements import DefaultRequirements


class PyroMySQLRequirements(DefaultRequirements):
    """
    Custom requirements class for pyro_mysql testing.

    This class inherits all requirements from SQLAlchemy's DefaultRequirements
    but overrides the implicit bound requirements to include pyro_mysql in
    the exclusion lists alongside other MySQL drivers.
    """

    @property
    def date_implicit_bound(self):
        return exclusions.closed()

    @property
    def time_implicit_bound(self):
        return exclusions.closed()

    @property
    def datetime_implicit_bound(self):
        return exclusions.closed()

    @property
    def mysql_for_update(self):
        return exclusions.open()

    @property
    def async_dialect_with_await_close(self):
        """dialect's cursor has a close() method called with await"""

        return only_on(
            [
                "+pyro_mysql_async",
            ]
        )
