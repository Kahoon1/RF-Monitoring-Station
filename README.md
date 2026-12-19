#auto RF monitoring station

An embedded RF spectrum monitoring and signal analysis system built 
with a Rabserry Pi 5 and RTL-SDR V3.

## Hardware
- Rasberry Pi 5
- RTL-SDR Blog V3
-Adjustable dipole antenna

##Project Objectives
-Real time IQ data acquisition
-FFT-based specturm analysis
-Automatic RF signal detection
-Signal bandwidth and SMR estimation
-Automated freq scanning
-Historical data logging
-Live visualization dashboard


##Development Progress


#Day 1
- Configured Rasberry Pi environment
-Installed and tested RTL-SDR drivers
-Established Python data acquisition
-Successfully captured 262,144 IQ samples
-Implemented receiver settling procedure

### Day 2
-Implemented 4096 point FFT spectrum analyzer
-Acheived 585.94 Hz freq bin spacing
-Reduced near clipping rate to 0.0874%
-Validated reciever retuning with FM signals

##Measured Spectrum

### 100 MHz Center Freq
![100 MHz Spectrum](plots/first_spectrum.png)

### 105 MHz Center Freq
![105 MHz_spectrum ](plots/spectrum_105Mhz.png)
