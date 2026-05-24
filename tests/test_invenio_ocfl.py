# SPDX-FileCopyrightText: 2021 Data Futures.
# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

"""Module tests."""


def test_version():
    """Test version import."""
    from invenio_ocfl import __version__
    assert __version__


def test_init(app):
    """Test extension initialization."""
    assert 'invenio-ocfl' in app.extensions
