---
draft: true
---

<!--
Outline for post two, fun-first. You write the prose. Under each heading are
the numbers and the one image that carries it. The careful stuff lives in a
short "how it's scored" box near the end and in the repo, not in the story.
Figures: results/figures/index.html. Delete these comments as you go.

Title options:
- Can AI keep up with the world's fastest rappers?
- I made 17 speech models transcribe Eminem. One survived Godzilla.
- BARS: Can AI Keep Up with the World's Fastest Rappers? (chosen 2026-12-07; the repo is now BARS, Benchmark for ASR on Rap Songs)
-->

## Transcription is Solved.. Or is it?

<!--
You love voice transcription and use it all day. So: how do the best models,
free local ones and paid APIs, handle the fastest humans on record?
The line to land early: Eminem's third verse on "Godzilla" is 10.6 syllables
per second. 17 models tried it. One got it nearly word for word.
-->

Using local speech-to-text (STT) or transcription models has totally changed how I work. I'm a pretty fast typer, but can easily speak 3x as fast, which allows me to output exactly what I want, or don't want, when working with AI. 

(I currently use [Hex by Anomaly](https://github.com/anomalyco/hex), fantastic open-source harness, runs locally on your device, etc.)

These local models have gotten so good, it can feel like transcription is basically solved right? 

Not quite. Although these model's quality progression within the last year has been an insane leap forward, a daily driver like myself will soon notice some bumps in the road. 

(When that time comes, check out [my Claude Code plugin for self-improving Hex](https://github.com/ACNoonan/hex-upsert))

So, I got curious; can any of these models reliably transcribe rap music? Especially by some of the fastest rappers out there?

Note: this benchmark is not necessarily representative of model reliability of normal, spoken word without a chorus and 808s.. but it doesn't feel totally irrelevant either? I've found the models that performed best here, do have an (anecdotal but) intuitive feel for being high-quality. 


## The boss fights

<!--
The six famous clips as levels, slow to fast. Who's still standing (under 25%
word error) at each one:

                      Lose      Way I   Speedom  Rap God  Worldwide  Godzilla
                      Yourself  Am               (fast)   Choppers   verse 3
  syllables/sec       5.5       5.5     9.0      9.6      10.0       10.6
  ElevenLabs Scribe   1%        2%      24%      10%      21%        9%
  OpenAI gpt-transc.  3%        7%      31%      14%      34%        15%
  Whisper large-v3    6%        9%      23%      28%      22%        26%
  Whisper turbo       5%        10%     23%      32%      86%        30%
  AssemblyAI          7%        9%      27%      39%      43%        31%
  Parakeet            11%       16%     33%      26%      52%        40%
  Deepgram Nova-3     9%        25%     78%      90%      100%       98%

- Scribe v2 is the only model under 25% on all six. 9% on Godzilla.
- Free, local Whisper large-v3 clears four of six and misses the last by a point.
- Good place for side-by-side transcript snippets: the real lyric, the best
  model, the funniest failure. Pick the funniest ones yourself.
-->

{{fig:boss-fights}}

## But they've all heard Eminem

<!--
These songs are all over the internet, so a model may be reciting. The fair
test: 20 tracks released after mid-2025, after the open models were trained.
JID, Joyner Lucas, Token, Tech N9ne, Doja Cat, GAWNE.
One or two sentences on you checking every lyric by ear at half speed. That's
the "I did the work" moment; keep it short and let it be a flex.
-->

## The leaderboard

<!--
Fresh tracks, word error rate, lower is better:
  1. ElevenLabs Scribe v2          17.0%
  2. Whisper large-v3 (free)       19.0%
  3. Whisper large-v3 turbo (free) 21.1%
  4. AssemblyAI Universal 3.6 Pro  21.3%
  5. OpenAI gpt-transcribe         22.7%
  6. xAI Grok STT 2.0              23.3%
  7. Voxtral Small Transcribe      24.4%
  8. Parakeet (free)               27.5%
  ...
 17. wav2vec2                      76.5%
Lines to consider:
- The best paid API beats a free model you can run on a laptop by 2 points.
- Five of nine paid APIs lose to that free model.
- Nobody is close to solving this. The winner still gets one word in six wrong.
-->

{{fig:leaderboard}}

## The ones that gave up

<!--
Deepgram Nova-3 returned a blank page on about half the fresh tracks: success
status, no words, billed. I checked on Deepgram's own API and got the same.
Gemini's and Google Chirp's transcription models did it too (seen through
OpenRouter only; say so in one clause).
OpenAI's gpt-4o-transcribe wrote the first line or two of five tracks and stopped.
This section is the shareable one. Show the empty box.
-->

{{fig:gave-up}}

## Things that surprised me

<!--
- Speed isn't the whole story. The slowest track, a Doja Cat hook, beat every
  model. Singing under a loud mix is harder than fast, clear rapping.
  (This also broke my original scoring; one line, link to the repo for more.)
- Famous tracks weren't easier for most models. Whisper large-v3: 19.7% on
  Eminem and friends, 19.0% on tracks it can't have heard. I said otherwise
  in the first post. Scribe is the exception (12% famous, 17% fresh).
- Crowd-sourced lyrics are about 9% wrong, mostly at the edges of a clip.
  Fixing them changed every score and nobody's rank.
- I fine-tuned Whisper on 21 hours of rap. It didn't help.
-->

<!-- Optional figures for this section. Delete the ones you don't use. -->

{{fig:famous-vs-fresh}}

{{fig:metric}}

{{fig:heatmap}}

## How it's scored

<!--
- 30-second clips, lyrics checked by ear, word error rate after stripping
  punctuation and casing. Ad-libs and backing vocals are optional.
- A blank transcript counts as every word wrong.
- Scores come with 95% intervals; models within a couple of points are tied.
- No audio in the repo. A script fetches your own copies.
- Related work: Jam-ALT (AudioShake) for sung lyrics. This is the rap version.
-->

## Think your model can do better?

<!--
Add a model in one command; send a pull request or a transcript folder.
New tracks get added each season so nobody can memorise the test.
Next: a live demo where the track plays and the captions try to keep up.
-->

## Sources

- [Jam-ALT](https://arxiv.org/abs/2408.06370), the benchmark for sung lyrics
- [MUSDB-ALT](https://arxiv.org/abs/2506.15514)
- [Open ASR Leaderboard](https://arxiv.org/abs/2510.06961)
- [BARS on GitHub](https://github.com/ACNoonan/bars)
