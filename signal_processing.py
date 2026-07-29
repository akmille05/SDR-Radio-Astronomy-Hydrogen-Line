import numpy as np
from scipy import signal
import matplotlib.pyplot as plt


class SignalProc:

    def remove_dc(self, iq):
        """Remove DC offset."""
        return iq - np.mean(iq)

    def apply_window(self, iq, window="hann"):
        """Apply a window before FFT."""
        if window == "hann":
            w = signal.windows.hann(len(iq))
        elif window == "hamming":
            w = signal.windows.hamming(len(iq))
        else:
            w = np.ones(len(iq))

        return iq * w

    def fft(self, iq):
        """Compute FFT."""
        return np.fft.fftshift(np.fft.fft(iq))

    def frequencies(self, sample_rate, N):
        """Frequency axis."""
        return np.fft.fftshift(
            np.fft.fftfreq(N, d=1/sample_rate)
        )

    def power_spectrum(self, fft_data):
        """Power spectrum in dB."""
        return 20 * np.log10(np.abs(fft_data) + 1e-12)

    def average_spectrum(self, spectra):
        """Average multiple FFTs."""
        return np.mean(np.asarray(spectra), axis=0)

    def lowpass(self, iq, cutoff, sample_rate):
        b, a = signal.butter(
            5,
            cutoff/(sample_rate/2),
            btype='low'
        )
        return signal.filtfilt(b, a, iq)

    def detect_peak(self, power):
        """Return strongest signal."""
        return np.argmax(power)