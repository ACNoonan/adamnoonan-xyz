---
draft: true
---

## Transcription is solved.. or is it?

Using local speech-to-text (STT) models has totally changed how I work. I'm a pretty fast typer, but I can easily speak 3x as fast, which lets me say exactly what I want, or don't want, when working with AI.

(I currently use [Hex by Anomaly](https://github.com/anomalyco/hex): a fantastic open-source harness that runs locally on your device.)

These local models have gotten so good that it can feel like transcription is basically solved, right?

Not quite. The jump in quality over the last year has been insane, but a daily driver like me still hits some bumps in the road.

(When that time comes, check out [my Claude Code plugin for self-improving Hex](https://github.com/ACNoonan/hex-upsert).)

So I got curious: can any of these models reliably transcribe rap? Especially the fastest rappers out there? Eminem's third verse on "Godzilla" runs at 10.6 syllables per second. I gave it to 17 speech models, free local ones and paid APIs. One got it nearly word for word.

A note before the numbers: this benchmark doesn't tell you how a model handles normal speech, with no chorus and no 808s. It doesn't feel totally irrelevant either. The models that did best here are also the ones that feel best to me in daily use, which is anecdotal, but I believe it.

## The boss fights

I started with six famous clips and lined them up like levels in a game, slow to fast. "Lose Yourself" and "The Way I Am" sit at a comfortable 5.5 syllables per second. Then come "Speedom" (9.0), the fast part of "Rap God" (9.6), "Worldwide Choppers" (10.0) and the final boss, "Godzilla" verse 3 (10.6).

A model clears a level if it gets fewer than 25% of the words wrong.

{{fig:boss-fights}}

ElevenLabs Scribe v2 is the only model that clears all six, and it gets "Godzilla" at 9%. The free, local Whisper large-v3 clears four of six and misses "Godzilla" by a single point. Most models handle the first two levels. After that it gets ugly fast: Deepgram Nova-3 goes from 9% on "Lose Yourself" to 98% on "Godzilla".

## But they've all heard Eminem

There's a catch. These songs are all over the internet, lyrics included, so a model might be reciting instead of listening.

The fair test is music the models can't have heard. I collected 20 tracks released after mid-2025, after the open models were trained: JID, Joyner Lucas, Token, Tech N9ne, Doja Cat, GAWNE and more. Then I checked every lyric by ear at half speed, which took two days. It's the least glamorous part of this project, and it's the reason I trust the numbers below.

## The leaderboard

Here's how all 17 models did on the fresh tracks. The score is word error rate, so lower is better.

{{fig:leaderboard}}

Three things stand out:

- The best paid API beats a free model you can run on a laptop by 2 points: Scribe v2 at 17.0%, Whisper large-v3 at 19.0%.
- Five of the nine paid APIs lose to that free model.
- Nobody is close to solving this. The winner still gets one word in six wrong.

## The ones that gave up

Some models didn't get words wrong. They just didn't write any.

{{fig:gave-up}}

Deepgram Nova-3 returned a blank page on about half the fresh tracks: a success status, no words, and a bill. I ran those again on Deepgram's own API and got the same thing. Gemini's and Google Chirp's transcription models did it too, though I only tested those through OpenRouter. OpenAI's gpt-4o-transcribe wrote the first line or two of five tracks and then stopped.

A wrong transcript at least shows you it's wrong. An empty one with a success code looks like silence.

## Things that surprised me

**Speed isn't the whole story.** The slowest track in the set, a Doja Cat hook at 4.4 syllables per second, beat every model. Singing under a loud mix turns out to be harder than fast, clear rapping. (This also broke my original scoring. The details are in the repo.)

{{fig:metric}}

**Famous tracks weren't easier for most models.** Whisper large-v3 scores 19.7% on Eminem and friends, and 19.0% on tracks it can't have heard. I said otherwise in the first version of this post, and I was wrong. Scribe is the exception: 12% on the famous tracks, 17% on the fresh ones.

{{fig:famous-vs-fresh}}

**Crowd-sourced lyrics are about 9% wrong,** mostly at the edges of a clip. Fixing them changed every score and nobody's rank.

**I fine-tuned Whisper on 21 hours of rap. It didn't help.**

And here's every model on every fresh track, if you want to go looking for your favourite:

{{fig:heatmap}}

## How it's scored

- Clips are about 30 seconds, with lyrics checked by ear.
- The score is word error rate after stripping punctuation and casing. Ad-libs and backing vocals are optional.
- A blank transcript counts as every word wrong.
- Scores come with 95% intervals. Models within a couple of points of each other are tied.
- There's no audio in the repo. A script fetches your own copies.
- Related work: Jam-ALT, from AudioShake, does this for sung lyrics. BARS is the rap version.

## Think your model can do better?

Everything is in the [BARS repo](https://github.com/ACNoonan/bars), which stands for Benchmark for ASR on Rap Songs. Run your model on the same clips and send a pull request, or just send me a folder of transcripts and I'll score it.

I'll keep adding new tracks, so nobody can memorise the test. Next up is a live demo: the track plays, and the captions try to keep up.

## Sources

- [Jam-ALT](https://arxiv.org/abs/2408.06370), the benchmark for sung lyrics
- [MUSDB-ALT](https://arxiv.org/abs/2506.15514)
- [Open ASR Leaderboard](https://arxiv.org/abs/2510.06961)
- [BARS on GitHub](https://github.com/ACNoonan/bars)
