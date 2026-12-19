#day 2 RF spectrum analyzer

## Objective
Develop and validate FF-based RF spectrum
analyzer with real world IQ samples

## Receiver Configuration
-Sample rate: 2.4 MS/s
-FFT size: 4096
-Freq bin spacing: 585.94 Hz
-Capture size: 262144 complex samples
-Selected receiver gain: 7.7 dB
-Antenna length: approximately 75 cm per rod

## gain characterization
|Gain (db)|Near Clipping (%)|
|---------|-----------------|
|19.7     |5.5134           |
|9.9      |1.0826           |
|7.7      |0.0874	    |

Near clipping percentage deacreased by 98.4%. Antenna configuration changed
after the first measurement, limiting comparison

## Freq Validation

Center freq: 100MHz
Observed Signals
-99.5 MHz
-100.3 MHz
-101.1 MHz

Center freq: 105MHz
Observed Signals
-104.1 MHz
-105.1 MHz
-105.9 MHz

##Results 
Succesfully implemented IQ acquisition,
FFT processing, freq-axis generation,
and relative power spectrum visualization.

Receiver retuning was validated against 
expected FM broadcast freq.

##Limitations
- Single block FFT produces noisy spectrum
- Power measurements are not calibrated in dBm.
- PPL initalization warning remains present.
- No windowing or spectrum averaging yet.

##Next steps
-Hann windowing
-FFT size comparison
-Spectrum averaging
-Noise floor estimation

