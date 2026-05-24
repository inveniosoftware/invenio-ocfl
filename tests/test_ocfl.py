# SPDX-FileCopyrightText: 2021 Data Futures.
# SPDX-FileCopyrightText: 2021 CERN.
# SPDX-License-Identifier: MIT

from ocfl import Object as OCFLObject, VersionMetadata


def test_ocflpy(tmpdir):
    o = OCFLObject(identifier='12345-abcde')
