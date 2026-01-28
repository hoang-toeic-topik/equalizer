# Audio Equalizer - Digital Signal Processing Project

## Repository
- **GitHub**: [https://github.com/hoang-toeic-topik/equalizer](https://github.com/hoang-toeic-topik/equalizer)
- **Branch**: `develop`

## Overview
This project implements a digital audio equalizer with support for three different filtering methods:
- **FIR (Finite Impulse Response)** - Using Hamming window
- **IIR (Infinite Impulse Response)** - Using Butterworth bandpass filters
- **FFT (Fast Fourier Transform)** - Frequency domain processing

## Features
- ✅ 10-band equalizer with standard frequencies (31.25 Hz to 16 kHz)
- ✅ Three filtering methods (FIR, IIR, FFT)
- ✅ Waveform visualization (before/after)
- ✅ Frequency spectrum visualization (before/after)
- ✅ WAV file input/output support
- ✅ Adjustable gain per frequency band (-∞ to +∞ dB)

## Technical Specifications

### Frequency Bands (10-band equalizer)
| Band | Center Frequency |
|------|-----------------|
| 1    | 31.25 Hz        |
| 2    | 62.5 Hz         |
| 3    | 125 Hz          |
| 4    | 250 Hz          |
| 5    | 500 Hz          |
| 6    | 1000 Hz         |
| 7    | 2000 Hz         |
| 8    | 4000 Hz         |
| 9    | 8000 Hz         |
| 10   | 16000 Hz        |

### Filter Specifications

#### FIR Filter
- **Method**: `firwin` with Hamming window
- **Number of taps**: 101 (default)
- **Type**: Bandpass filter for each band
- **Advantages**: Linear phase, stable
- **Use case**: High-quality audio processing

#### IIR Filter
- **Method**: Butterworth bandpass filter
- **Order**: 4 (default)
- **Type**: Bandpass filter for each band
- **Advantages**: Lower computational cost
- **Use case**: Real-time processing

#### FFT Method
- **Method**: Frequency domain multiplication
- **Type**: Direct gain application in frequency domain
- **Advantages**: Fast for long signals
- **Use case**: Offline processing, analysis

## Installation

### 1. Clone the Repository
```bash
git clone git@github.com:hoang-toeic-topik/equalizer.git
cd equalizer
git checkout develop
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Basic Example
```python
from equalizer import AudioEqualizer

# Create equalizer instance
eq = AudioEqualizer(sample_rate=44100, num_bands=10, filter_type='FIR')

# Set gains (in dB)
eq.set_gain(0, 6)   # Boost bass at 31.25 Hz by +6 dB
eq.set_gain(5, -6)  # Cut mids at 1000 Hz by -6 dB
eq.set_gain(9, 6)   # Boost treble at 16000 Hz by +6 dB

# Load audio file
sample_rate, audio_data = eq.load_audio('input.wav')

# Process audio
equalized = eq.process(audio_data)

# Save output
eq.save_audio('output.wav', equalized)

# Generate visualizations
eq.plot_waveform(audio_data / 32767.0, equalized, "My Equalizer")
eq.plot_spectrum(audio_data / 32767.0, equalized, "My Equalizer")
```

### Running Tests
```bash
python test_equalizer.py
```

This will:
1. Generate a test audio file with multiple frequency components
2. Test all three filtering methods (FIR, IIR, FFT)
3. Generate output audio files for each method
4. Create waveform and spectrum comparison plots

## Output Files

After running the test script, you'll get:
- `test_audio.wav` - Generated test audio with 100 Hz, 1000 Hz, and 5000 Hz tones
- `output_fir.wav` - Audio processed with FIR filter
- `output_iir.wav` - Audio processed with IIR filter
- `output_fft.wav` - Audio processed with FFT method
- `waveform_comparison.png` - Time-domain waveform comparison
- `spectrum_comparison.png` - Frequency-domain spectrum comparison

## Project Structure
```
equalizer/
├── equalizer.py          # Core equalizer implementation
├── test_equalizer.py     # Test script
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── new_requirement.md   # Project requirements (Vietnamese)
```

## Requirements Met

### Mandatory Requirements ✅
- [x] Digital signal processing in Python
- [x] Filter implementation (FIR/IIR/FFT - all three implemented!)
- [x] Process audio from file (.wav format)
- [x] Waveform visualization (before/after equalization)

### Bonus Features ✅
- [x] Frequency spectrum visualization
- [x] Multiple filter methods to choose from
- [x] Modular, well-documented code

## Future Enhancements
- [ ] Real-time audio processing
- [ ] GUI with sliders for each band
- [ ] Music genre classification using Machine Learning
- [ ] Support for MP3 files
- [ ] Web application interface
- [ ] Mobile app version

## Technical Details

### Sample Rate
Default: 44100 Hz (CD quality)

### Bit Depth
16-bit signed integer (int16)

### Normalization
Output is automatically normalized to prevent clipping (95% of maximum amplitude)

## Authors
Digital Signal Processing Final Project

## License
Educational use only

