import numpy as np
from rtlsdr import RtlSdr
import time

#initialize rtl sdr
sdr = RtlSdr()

try:
	#setup receiver
	sdr.sample_rate = 2.4e6
	sdr.center_freq = 100e6
	sdr.gain = 19.7
	#let reciever settle
	time.sleep(0.5)
	#discard initial samples
	sdr.read_samples(32 * 1024)

	#capture  iq samples
	num_samples = 256 * 1024
	samples = sdr.read_samples(num_samples)

	#save samples
	np.save("data/first_capture.npy", samples)

	#display capture information
	print("SDR capture successful!")
	print("Center freq:", sdr.center_freq, "Hz")
	print("Sample rate:", sdr.sample_rate, "S/s")
	print("Number of samples:", len(samples))
	print("Capture duration:", len(samples) / sdr.sample_rate, "s")

	print("\nFirst 10 IQ samples:")
	print(samples[:10])


finally:
	sdr.close()
