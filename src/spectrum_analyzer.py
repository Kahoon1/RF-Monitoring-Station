import numpy as np
import matplotlib.pyplot as plt 
from rtlsdr import RtlSdr
import time

# 1. reciever parameters
CENTER_FREQ = 105e6
SAMPLE_RATE = 2.4e6
GAIN = 7.7
FFT_SIZE = 4096
NUM_SAMPLES = 256 * 1024

#2. configure sdr

sdr = RtlSdr()

try:
	sdr.sample_rate = SAMPLE_RATE
	sdr.center_freq = CENTER_FREQ
	sdr.gain = GAIN

	#Allows reciever to settle
	time.sleep(0.5)
	sdr.read_samples(32 * 1024)

	#capture IQ samples
	samples = sdr.read_samples(NUM_SAMPLES)

finally:
	sdr.close()

#3. use one block of samples
iq = samples[:FFT_SIZE]

#4. calculate fft
fft_result = np.fft.fft(iq)
fft_result = np.fft.fftshift(fft_result)

#5. calculate relative power
power = np.abs(fft_result / FFT_SIZE)**2
power_db = 10 * np.log10(power + 1e-12)

#6. create freq axis
frequencies = np.fft.fftfreq(FFT_SIZE, d=1 / SAMPLE_RATE)

frequencies = np.fft.fftshift(frequencies)
frequencies = (frequencies + CENTER_FREQ) / 1e6

#7. plot spectrum
plt.figure(figsize=(12,6))
plt.plot(frequencies, power_db, linewidth=0.8)

plt.title("RTL-SDR RF Spectrum Analyzer")
plt.xlabel("Frequenccy (MHz)")
plt.ylabel("Relative Power (dB)")
plt.grid(True)
plt.tight_layout()

#8. save and display graph
plt.savefig("plots/spectrum_105MHz.png", dpi=150)
plt.show()
