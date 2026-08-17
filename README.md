# Radio Astronomy Hydrogen Line SDR

## Overview

This project is a Software Defined Radio (SDR) application for observing the neutral hydrogen (HI) 21 cm spectral line at **1420.4058 MHz**. The program captures radio signals using a **HackRF One**, processes the received IQ samples, generates frequency spectra, and estimates the radial velocity of hydrogen clouds using the Doppler effect.

The project is intended as both a learning tool for digital signal processing (DSP) and a foundation for radio astronomy experiments.

---

## Features

* Capture IQ samples from a HackRF One SDR
* Perform Fast Fourier Transform (FFT) analysis
* Apply digital filtering to reduce unwanted signals
* Remove DC offset from received samples
* Compute power spectra
* Average multiple spectra to improve the signal-to-noise ratio
* Detect the strongest hydrogen line peak
* Estimate the radial velocity of hydrogen clouds using Doppler shift calculations

---

## Project Structure

```text
RadioAstronomy/
│
├── signal_processing.py    # FFT, filtering, spectrum processing
├── hydrogen_line.py    # Hydrogen line detection and velocity calculations
├── demodulate_signal.py    # Signal demodulation (future expansion)
├── test_values.py          # Mock testing for our values
├── visualization.py  # Processes the spectrum
├── calibration.py
├── observation.py
├── data_logger.py
└── README.md
```

---

## Hardware Requirements

* HackRF One SDR
* Antenna capable of receiving around **1420 MHz**
* Computer running Python 3.10 or newer

Optional:

* Low Noise Amplifier (LNA)
* 1420 MHz band-pass filter
* Hydrogen line horn or dish antenna

---

## Software Requirements

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Typical dependencies include:

* pyhackrf
* numpy
* scipy
* matplotlib
* python_hackrf

---

## Running the Project

Connect the HackRF One and verify it is detected.

Run the program:

```bash
python visualization.py
```

The program will:

1. Configure the HackRF
2. Collect IQ samples
3. Remove DC offset
4. Apply an optional window function
5. Compute the FFT
6. Generate a power spectrum
7. Detect the hydrogen spectral peak
8. Estimate the Doppler velocity

---

## Signal Processing Pipeline

```text
HackRF One
     │
     ▼
Receive IQ Samples
     │
     ▼
SignalProc
     |
     ▼
Remove DC Offset
     │
     ▼
Apply Window
     │
     ▼
Fast Fourier Transform (FFT)
     │
     ▼
Power Spectrum
     │
     ▼
Spectrum Averaging
     │
     ▼
IQ Correction
     │
     ▼
Noise Estimation
     │
     ▼
Hydrogen Peak Detection
     │
     ▼
Velocity Calculation
```

---

## Hydrogen Line

Neutral hydrogen atoms emit electromagnetic radiation at a rest frequency of

**1420.40575177 MHz**

This emission is known as the **21-centimeter hydrogen line** and is produced by the hyperfine transition of the hydrogen atom.

Because hydrogen clouds move relative to Earth, the observed frequency is slightly shifted due to the Doppler effect. Measuring this frequency shift allows the program to estimate the radial velocity of the emitting hydrogen gas.

The velocity is calculated using

[
v = \frac{f_0 - f}{f_0}c
]

where

* (f_0) is the rest frequency
* (f) is the observed frequency
* (c) is the speed of light

---

## Future Improvements

Planned additions include:

* Real-time waterfall display
* Live spectrum visualization
* Automatic peak fitting
* Gaussian hydrogen line fitting
* Radio Frequency Interference (RFI) detection and removal
* Multiple spectrum averaging modes
* Data logging to CSV and FITS files
* Graphical user interface
* Support for additional SDR hardware

---

## Educational Goals

This project demonstrates concepts in:

* Software Defined Radio
* Digital Signal Processing
* Fourier Transforms
* Spectral Analysis
* Radio Astronomy
* Doppler Shift Measurements
* Scientific Computing with Python

---
