# Session 2 feedback for Alex

Good work. The DFT, the STFT and the spectrum plot are correct, all 13 tests pass, and you followed the rules (no `np.fft` in Task 1, no library STFT in Task 2). The spectrogram plot needs one fix. The rest of the list is about making the plots easier to read and the code shorter.

This covers commit `49da4f5`. The improved version is in [best_answer.py](../best_answer.py).

## To fix

**1. The spectrograms are squashed into a vertical line (Task 4).**

Your calculation is right, but `plt.imshow` draws one unit on the x axis as long as one unit on the y axis. Here that means 1 second is as long as 1 Hz, so 30 seconds next to 22,050 Hz has almost no width. Add `aspect="auto"` to fill the panel:

```python
plt.imshow(image.T, origin="lower", aspect="auto", extent=[0.0, seconds, 0.0, rate / 2.0])
```

The tests don't check this, so they passed anyway. Always open the saved figures as well.

## To improve

**2. Zoom in on the frequencies that matter (Tasks 3 and 4).** At least 99.8% of the energy in each piece is below 5000 Hz, but the plots go up to 22,050 Hz. Use `plt.xlim(0, 5000)` for the spectrum and `plt.ylim(0, 5000)` for the spectrogram.

**3. Use the same dB range in every spectrum (Task 3).** Each panel currently picks its own range, so the same height means a different level for each instrument. `plt.ylim(-80, 5)` makes them comparable.

**4. Limit the color range of the spectrogram (Task 4).** The values go down to -200 dB, and most of the image is below -80 dB, which is close to silence. With `vmin=-80` the colors are spent on the notes instead.

**5. Add a colorbar (Task 4).** Without one, the reader can't tell what level a color stands for: `plt.colorbar(label="Magnitude (dB)")`.

**6. Let NumPy do the loops.** Your loops are correct and match the pseudocode. These do the same with less code:

| Task | Instead of | Use |
|---|---|---|
| 1 | two nested loops | a matrix product (see `dft()` in `best_answer.py`) |
| 2 | looping over the frames | `np.fft.rfft(rows * window, axis=1)` |
| 3 | building `freqs` in a loop | `np.fft.rfftfreq(len(audio), 1 / rate)` |

For 1024 samples, your DFT took 411 ms, the matrix version 18 ms, and `np.fft.fft` 0.009 ms. The matrix version still does N² multiplications, only faster. The FFT needs about N log N, which is why we use it for real audio.

**7. Delete the `# TODO` comments** once a task is done.

## Figures

### Spectrogram of the whole piece

Yours:

![Alex's spectrograms, squashed into vertical lines](alex_spectrograms.png)

Improved (items 1, 2, 4 and 5):

![Improved spectrograms, 0 to 5000 Hz with a colorbar](best_spectrograms.png)

### Spectrum of the first note

Yours:

![Alex's spectra, 0 to 22,050 Hz](alex_spectra.png)

Improved (items 2 and 3):

![Improved spectra, 0 to 5000 Hz with the same dB range](best_spectra.png)
