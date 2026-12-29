"""Centroiding after reconstructing a profile from known peaks."""

import numpy as np
import pytest

from pymzml.spec import Spectrum


@pytest.mark.parametrize(
    "expected",
    [[], [(500.0004, 10.0), (700.0003, 20.0)]],
    ids=["empty", "two-isolated-peaks"],
)
def test_centroiding_recovers_reprofiled_peaks_in_mz_order(expected):
    spectrum = Spectrum(measured_precision=5e-6)
    spectrum.set_peaks(expected[::-1], "raw")
    spectrum.peaks("reprofiled")

    np.testing.assert_allclose(spectrum.peaks("centroided"), expected, rtol=5e-6)
