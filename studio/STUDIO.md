# How the Shorts are made

Faceless hand-drawn characters, Anton headlines, gold/teal/red/cream palette, word-by-word captions, AI narrator, end card.

1. **Script**: 130-145 words, about 55 seconds. Hook in the first sentence, end on a question. Every fact from a court opinion, or a reliable source when the opinion is silent. Closed historic cases only.
2. **Narration**: Speko `audio.synthesize`, voice `Adrian`, provider `soniox:tts-rt-v2`, `timestamps: true`. Save the WAV as `audio/<id>.wav`.
3. **`<id>.json`**: `{"dur": audio seconds + 2.6, "words": [{"t": "Word", "s": start}]}`. Fix misheard names here: captions use this text.
4. **`<id>.js`**: `const SC=[[draw(t,p), endSecond], ...]`, one scene per sentence, last one `endcard(t,'QUESTION?')` ending at 99. Props live in `lib.js`.
5. `python3 render.py <id> 3 8 15` writes stills to `out/`. Look at every scene before the full `python3 render.py <id>` (about 6 minutes), then `python3 mix.py <id> short-N-name.mp4`.
6. Commit the mp4 to the repo root, schedule its raw GitHub URL in Metricool.

## Cases used
- Shorts 1-3: L. Ewing Scott (People v. Scott, 1959)
- Short 4: Robert "Rattlesnake" James (People v. Lisenba, 1939)
- Short 5: David Lamson (People v. Lamson, 1934)
- Short 6: Oscar Albertson (People v. Albertson, 1944)
- Short 7: Thomas Bram, the Herbert Fuller (Bram v. United States, 1897)
