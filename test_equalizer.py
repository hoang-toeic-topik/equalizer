"""
Test script for Audio Equalizer
Tests the equalizer with a sample audio file
"""

import numpy as np
from equalizer import AudioEqualizer
import os


def generate_test_audio(filename='test_audio.wav', duration=3, sample_rate=44100):
    """
    Generate a test audio file with multiple frequency components
    
    Args:
        filename: Output filename
        duration: Duration in seconds
        sample_rate: Sample rate in Hz
    """
    from scipy.io import wavfile
    
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # Create a signal with multiple frequency components
    # Low frequency (100 Hz)
    signal_low = 0.3 * np.sin(2 * np.pi * 100 * t)
    # Mid frequency (1000 Hz)
    signal_mid = 0.3 * np.sin(2 * np.pi * 1000 * t)
    # High frequency (5000 Hz)
    signal_high = 0.3 * np.sin(2 * np.pi * 5000 * t)
    
    # Combine signals
    audio_signal = signal_low + signal_mid + signal_high
    
    # Normalize
    audio_signal = audio_signal / np.max(np.abs(audio_signal)) * 0.8
    
    # Convert to int16
    audio_int16 = (audio_signal * 32767).astype(np.int16)
    
    # Save
    wavfile.write(filename, sample_rate, audio_int16)
    print(f"Generated test audio file: {filename}")
    
    return filename


def test_equalizer_fir():
    """Test FIR-based equalizer"""
    print("\n" + "="*60)
    print("Testing FIR Equalizer")
    print("="*60)
    
    # Create equalizer
    eq = AudioEqualizer(sample_rate=44100, num_bands=10, filter_type='FIR')
    
    # Set some gains (boost bass, cut mids, boost highs)
    eq.set_gain(0, 6)   # +6 dB at 31.25 Hz
    eq.set_gain(1, 6)   # +6 dB at 62.5 Hz
    eq.set_gain(4, -6)  # -6 dB at 500 Hz
    eq.set_gain(5, -6)  # -6 dB at 1000 Hz
    eq.set_gain(8, 6)   # +6 dB at 8000 Hz
    eq.set_gain(9, 6)   # +6 dB at 16000 Hz
    
    print(f"Band frequencies: {eq.band_frequencies}")
    print(f"Gains (linear): {eq.gains}")
    
    # Load audio
    sample_rate, audio_data = eq.load_audio('test_audio.wav')
    print(f"Loaded audio: sample_rate={sample_rate}, length={len(audio_data)}")
    
    # Process
    print("Processing audio with FIR filter...")
    equalized = eq.process(audio_data)
    
    # Save
    eq.save_audio('output_fir.wav', equalized)
    print("Saved equalized audio: output_fir.wav")
    
    # Plot
    print("Generating plots...")
    eq.plot_waveform(audio_data / 32767.0, equalized, "FIR Equalizer")
    eq.plot_spectrum(audio_data / 32767.0, equalized, "FIR Equalizer")
    print("Saved plots: waveform_comparison.png, spectrum_comparison.png")
    
    return eq, audio_data, equalized


def test_equalizer_iir():
    """Test IIR-based equalizer"""
    print("\n" + "="*60)
    print("Testing IIR Equalizer")
    print("="*60)
    
    # Create equalizer
    eq = AudioEqualizer(sample_rate=44100, num_bands=10, filter_type='IIR')
    
    # Set same gains as FIR test
    eq.set_gain(0, 6)
    eq.set_gain(1, 6)
    eq.set_gain(4, -6)
    eq.set_gain(5, -6)
    eq.set_gain(8, 6)
    eq.set_gain(9, 6)
    
    # Load audio
    sample_rate, audio_data = eq.load_audio('test_audio.wav')
    print(f"Loaded audio: sample_rate={sample_rate}, length={len(audio_data)}")
    
    # Process
    print("Processing audio with IIR filter...")
    equalized = eq.process(audio_data)
    
    # Save
    eq.save_audio('output_iir.wav', equalized)
    print("Saved equalized audio: output_iir.wav")
    
    return eq, audio_data, equalized


def test_equalizer_fft():
    """Test FFT-based equalizer"""
    print("\n" + "="*60)
    print("Testing FFT Equalizer")
    print("="*60)
    
    # Create equalizer
    eq = AudioEqualizer(sample_rate=44100, num_bands=10, filter_type='FFT')
    
    # Set same gains as FIR test
    eq.set_gain(0, 6)
    eq.set_gain(1, 6)
    eq.set_gain(4, -6)
    eq.set_gain(5, -6)
    eq.set_gain(8, 6)
    eq.set_gain(9, 6)
    
    # Load audio
    sample_rate, audio_data = eq.load_audio('test_audio.wav')
    print(f"Loaded audio: sample_rate={sample_rate}, length={len(audio_data)}")
    
    # Process
    print("Processing audio with FFT method...")
    equalized = eq.process(audio_data)
    
    # Save
    eq.save_audio('output_fft.wav', equalized)
    print("Saved equalized audio: output_fft.wav")
    
    return eq, audio_data, equalized


def main():
    """Main test function"""
    print("Audio Equalizer Test Suite")
    print("="*60)
    
    # Generate test audio if it doesn't exist
    if not os.path.exists('test_audio.wav'):
        generate_test_audio()
    
    # Test all three methods
    test_equalizer_fir()
    test_equalizer_iir()
    test_equalizer_fft()
    
    print("\n" + "="*60)
    print("All tests completed successfully!")
    print("="*60)
    print("\nGenerated files:")
    print("  - output_fir.wav (FIR filtered)")
    print("  - output_iir.wav (IIR filtered)")
    print("  - output_fft.wav (FFT filtered)")
    print("  - waveform_comparison.png")
    print("  - spectrum_comparison.png")


if __name__ == "__main__":
    main()

