# LastWave Android plugins

Custom skins and sound modules for LastWave Native. The existing skin folders
are unchanged.

## Afterglow Reverb

A dedicated reverb for full songs, with filtered stereo ambience, pre-delay,
gentle ducking, seven controls and four presets: **Clean Room**, **Warm Hall**,
**Vocal Air** and **Dreamscape**. It does not change the song's speed or pitch.

- **Install:** download [`packages/afterglow-reverb-1.0.lwp`](packages/afterglow-reverb-1.0.lwp),
  then use **Settings → Sound modules → +** in LastWave.
- **Source:** [`sounds/reverb/`](sounds/reverb/), including the manifest and
  original PNG/SVG logo. These are identical to the official marketplace PR
  [Clash-Projects/LastWaveNative-Plugins#12](https://github.com/Clash-Projects/LastWaveNative-Plugins/pull/12).
- **Requirements and tuning:** see the [module guide](sounds/reverb/README.md).
  The app needs the newer sound-module `.lwp` importer and `ambience` support
  on `feat/app-skins`; older app builds reject this module.

The ready-to-import package contains only `sound.json` and `logo.png`. It has
no executable code or bundled music. Its bytes are the official marketplace
builder's output, checked against the source files here. The module guide's
CI/build instructions describe that official repository, not this personal
repository.

To make a local package without extra tools:

```sh
mkdir -p dist
(cd sounds/reverb && python3 -m zipfile -c ../../dist/afterglow-reverb.lwp sound.json logo.png)
```

This development zip installs the same content, but does not use the official
builder's fixed timestamps or content-hashed filename.
