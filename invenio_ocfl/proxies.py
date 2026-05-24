# SPDX-FileCopyrightText: 2021 Data Futures.
# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

"""Helper proxy to the state object."""

from flask import current_app
from werkzeug.local import LocalProxy

current_ocfl = LocalProxy(
    lambda: current_app.extensions['invenio-ocfl']
)
"""Helper proxy to get the current OCFL extension."""
