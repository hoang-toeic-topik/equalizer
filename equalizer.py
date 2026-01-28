"""
Audio Equalizer - Core Module
Implements digital signal processing for audio equalization using FIR, IIR, and FFT methods
"""

import numpy as np
from scipy import signal
from scipy.io import wavfile
import matplotlib.pyplot as plt


class AudioEqualizer:
    """
    Main equalizer class supporting multiple filtering methods
    """
    
    def __init__(self, sample_rate=44100, num_bands=10, filter_type='FIR'):
        """
        Initialize the equalizer
        
        Args:
            sample_rate: Audio sampling rate in Hz
            num_bands: Number of frequency bands
            filter_type: Type of filter ('FIR', 'IIR', or 'FFT')
        """
        self.sample_rate = sample_rate
        self.num_bands = num_bands
        self.filter_type = filter_type
        self.gains = np.ones(num_bands)  # Default gain = 1 (0 dB)
        
        # Define frequency bands (10-band equalizer)
        self.band_frequencies = self._calculate_band_frequencies()
        
    def _calculate_band_frequencies(self):
        """
        Calculate center frequencies for each band
        Standard 10-band equalizer frequencies
        """
        if self.num_bands == 10:
            # Standard 10-band equalizer frequencies (Hz)
            return [31.25, 62.5, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
        else:
            # Logarithmically spaced frequencies
            return np.logspace(np.log10(20), np.log10(20000), self.num_bands)
    
    def set_gain(self, band_index, gain_db):
        """
        Set gain for a specific band
        
        Args:
            band_index: Index of the frequency band (0 to num_bands-1)
            gain_db: Gain in decibels
        """
        if 0 <= band_index < self.num_bands:
            self.gains[band_index] = 10 ** (gain_db / 20)  # Convert dB to linear
        else:
            raise ValueError(f"Band index must be between 0 and {self.num_bands-1}")
    
    def design_fir_filter(self, band_index, numtaps=101):
        """
        Design FIR bandpass filter for a specific band
        
        Args:
            band_index: Index of the frequency band
            numtaps: Number of filter coefficients (odd number recommended)
        
        Returns:
            FIR filter coefficients
        """
        center_freq = self.band_frequencies[band_index]
        
        # Calculate bandwidth (octave-based)
        if band_index == 0:
            low_freq = 20
            high_freq = (self.band_frequencies[band_index] + self.band_frequencies[band_index + 1]) / 2
        elif band_index == self.num_bands - 1:
            low_freq = (self.band_frequencies[band_index - 1] + self.band_frequencies[band_index]) / 2
            high_freq = min(20000, self.sample_rate / 2 - 100)
        else:
            low_freq = (self.band_frequencies[band_index - 1] + self.band_frequencies[band_index]) / 2
            high_freq = (self.band_frequencies[band_index] + self.band_frequencies[band_index + 1]) / 2
        
        # Normalize frequencies
        nyquist = self.sample_rate / 2
        low_norm = low_freq / nyquist
        high_norm = high_freq / nyquist
        
        # Design bandpass filter using Hamming window
        fir_coeff = signal.firwin(numtaps, [low_norm, high_norm], pass_zero=False, window='hamming')
        
        return fir_coeff
    
    def design_iir_filter(self, band_index, order=4):
        """
        Design IIR bandpass filter for a specific band
        
        Args:
            band_index: Index of the frequency band
            order: Filter order
        
        Returns:
            IIR filter coefficients (b, a)
        """
        center_freq = self.band_frequencies[band_index]
        
        # Calculate bandwidth
        if band_index == 0:
            low_freq = 20
            high_freq = (self.band_frequencies[band_index] + self.band_frequencies[band_index + 1]) / 2
        elif band_index == self.num_bands - 1:
            low_freq = (self.band_frequencies[band_index - 1] + self.band_frequencies[band_index]) / 2
            high_freq = min(20000, self.sample_rate / 2 - 100)
        else:
            low_freq = (self.band_frequencies[band_index - 1] + self.band_frequencies[band_index]) / 2
            high_freq = (self.band_frequencies[band_index] + self.band_frequencies[band_index + 1]) / 2
        
        # Normalize frequencies
        nyquist = self.sample_rate / 2
        low_norm = low_freq / nyquist
        high_norm = high_freq / nyquist
        
        # Design Butterworth bandpass filter
        b, a = signal.butter(order, [low_norm, high_norm], btype='band')
        
        return b, a
    
    def apply_fir_equalization(self, audio_data):
        """
        Apply FIR-based equalization to audio data
        
        Args:
            audio_data: Input audio signal (numpy array)
        
        Returns:
            Equalized audio signal
        """
        output = np.zeros_like(audio_data, dtype=np.float64)
        
        for band_idx in range(self.num_bands):
            # Design filter for this band
            fir_coeff = self.design_fir_filter(band_idx)
            
            # Apply filter
            filtered = signal.lfilter(fir_coeff, 1.0, audio_data)
            
            # Apply gain and accumulate
            output += filtered * self.gains[band_idx]
        
        return output

    def apply_iir_equalization(self, audio_data):
        """
        Apply IIR-based equalization to audio data

        Args:
            audio_data: Input audio signal (numpy array)

        Returns:
            Equalized audio signal
        """
        output = np.zeros_like(audio_data, dtype=np.float64)

        for band_idx in range(self.num_bands):
            # Design filter for this band
            b, a = self.design_iir_filter(band_idx)

            # Apply filter
            filtered = signal.lfilter(b, a, audio_data)

            # Apply gain and accumulate
            output += filtered * self.gains[band_idx]

        return output

    def apply_fft_equalization(self, audio_data):
        """
        Apply FFT-based equalization to audio data

        Args:
            audio_data: Input audio signal (numpy array)

        Returns:
            Equalized audio signal
        """
        # Perform FFT
        fft_data = np.fft.rfft(audio_data)
        frequencies = np.fft.rfftfreq(len(audio_data), 1/self.sample_rate)

        # Create gain curve
        gain_curve = np.ones(len(frequencies))

        for band_idx in range(self.num_bands):
            center_freq = self.band_frequencies[band_idx]

            # Calculate bandwidth
            if band_idx == 0:
                low_freq = 20
                high_freq = (self.band_frequencies[band_idx] + self.band_frequencies[band_idx + 1]) / 2
            elif band_idx == self.num_bands - 1:
                low_freq = (self.band_frequencies[band_idx - 1] + self.band_frequencies[band_idx]) / 2
                high_freq = min(20000, self.sample_rate / 2)
            else:
                low_freq = (self.band_frequencies[band_idx - 1] + self.band_frequencies[band_idx]) / 2
                high_freq = (self.band_frequencies[band_idx] + self.band_frequencies[band_idx + 1]) / 2

            # Apply gain to frequencies in this band
            band_mask = (frequencies >= low_freq) & (frequencies <= high_freq)
            gain_curve[band_mask] = self.gains[band_idx]

        # Apply gain curve
        fft_data_eq = fft_data * gain_curve

        # Inverse FFT
        output = np.fft.irfft(fft_data_eq, len(audio_data))

        return output

    def process(self, audio_data):
        """
        Process audio data using the selected filter type

        Args:
            audio_data: Input audio signal (numpy array)

        Returns:
            Equalized audio signal
        """
        # Normalize input
        audio_float = audio_data.astype(np.float64)

        if self.filter_type == 'FIR':
            output = self.apply_fir_equalization(audio_float)
        elif self.filter_type == 'IIR':
            output = self.apply_iir_equalization(audio_float)
        elif self.filter_type == 'FFT':
            output = self.apply_fft_equalization(audio_float)
        else:
            raise ValueError(f"Unknown filter type: {self.filter_type}")

        # Normalize output to prevent clipping
        # Handle NaN and inf values
        output = np.nan_to_num(output, nan=0.0, posinf=0.0, neginf=0.0)

        max_val = np.max(np.abs(output))
        if max_val > 0:
            output = output / max_val * 0.95

        return output

    def load_audio(self, filename):
        """
        Load audio file

        Args:
            filename: Path to audio file

        Returns:
            Tuple of (sample_rate, audio_data)
        """
        sample_rate, audio_data = wavfile.read(filename)
        self.sample_rate = sample_rate

        # Convert stereo to mono if needed
        if len(audio_data.shape) > 1:
            audio_data = np.mean(audio_data, axis=1)

        return sample_rate, audio_data

    def save_audio(self, filename, audio_data):
        """
        Save audio file

        Args:
            filename: Output filename
            audio_data: Audio data to save
        """
        # Convert to int16
        audio_int16 = (audio_data * 32767).astype(np.int16)
        wavfile.write(filename, self.sample_rate, audio_int16)

    def plot_waveform(self, original, equalized, title="Audio Waveform"):
        """
        Plot waveform comparison

        Args:
            original: Original audio signal
            equalized: Equalized audio signal
            title: Plot title
        """
        time = np.arange(len(original)) / self.sample_rate

        plt.figure(figsize=(12, 6))

        plt.subplot(2, 1, 1)
        plt.plot(time, original, linewidth=0.5)
        plt.title(f"{title} - Original")
        plt.xlabel("Time (s)")
        plt.ylabel("Amplitude")
        plt.grid(True, alpha=0.3)

        plt.subplot(2, 1, 2)
        plt.plot(time, equalized, linewidth=0.5)
        plt.title(f"{title} - Equalized")
        plt.xlabel("Time (s)")
        plt.ylabel("Amplitude")
        plt.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig('waveform_comparison.png', dpi=150)
        plt.close()

    def plot_spectrum(self, original, equalized, title="Audio Spectrum"):
        """
        Plot frequency spectrum comparison

        Args:
            original: Original audio signal
            equalized: Equalized audio signal
            title: Plot title
        """
        # Compute FFT
        fft_original = np.fft.rfft(original)
        fft_equalized = np.fft.rfft(equalized)
        frequencies = np.fft.rfftfreq(len(original), 1/self.sample_rate)

        # Compute magnitude in dB
        mag_original = 20 * np.log10(np.abs(fft_original) + 1e-10)
        mag_equalized = 20 * np.log10(np.abs(fft_equalized) + 1e-10)

        plt.figure(figsize=(12, 6))

        plt.subplot(2, 1, 1)
        plt.semilogx(frequencies, mag_original, linewidth=0.5)
        plt.title(f"{title} - Original")
        plt.xlabel("Frequency (Hz)")
        plt.ylabel("Magnitude (dB)")
        plt.grid(True, alpha=0.3)
        plt.xlim([20, self.sample_rate/2])

        plt.subplot(2, 1, 2)
        plt.semilogx(frequencies, mag_equalized, linewidth=0.5)
        plt.title(f"{title} - Equalized")
        plt.xlabel("Frequency (Hz)")
        plt.ylabel("Magnitude (dB)")
        plt.grid(True, alpha=0.3)
        plt.xlim([20, self.sample_rate/2])

        plt.tight_layout()
        plt.savefig('spectrum_comparison.png', dpi=150)
        plt.close()

