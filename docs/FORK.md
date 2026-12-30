# Alex's fork: a mod on upstream

Rule: upstream code and settings stay as they are; this fork only adds a
small layer on top, so merging a new upstream version stays easy. When
upstream grows its own version of a fork feature, upstream wins and the
fork copy goes.

## What the layer adds

- Default layout only: weather + music pill left, apps centred, tray
  chevron + clock/status right. Every island can still be moved or
  switched off in Settings, as upstream allows.
- Wheel over an app turns that app's volume by default (upstream setting,
  fork default), shown top-centre with the app name. Settings can still
  switch it to window cycling or off. The config key is `app_wheel` so an
  old upstream `wheel = "nothing"` cannot silently disable it.
- Notifications and volume sit top-centre as their own glass; the music
  pill never morphs into them. Clicking the pill opens only the audio.
- Tray chevron with pinned icons, hidden-icons grid and Pin/Hide menus;
  Explorer's eject icon opens Smooth's eject instead of duplicating it.
- Calendar panel tall at the right, month never folded; Start centred
  just above the bar, with the Windows account picture.
- Drawn weather icons instead of glyphs.

## What it must never do

- Split an upstream island in two (the separate Clock island duplicated
  the date beside quick settings; removed, Status is clock + status).
- Draw the same thing twice (app volume drew bar + percent, then
  `level()` drew them again; only `level()` draws now).
- Force an island back after Settings removed it, or ignore an upstream
  setting. Defaults may differ; choices may not.

## Updates

- The in-app updater points at this fork (`REPO` in `crates/core/src/release.rs`),
  never upstream, so an update cannot wipe the mod.
- Fork version: upstream X.Y.Z becomes X.Y.(Z*10+1); fork-only fixes use
  Z*10+2..9 (`.github/fork/bump.py`).
- `.github/workflows/fork-update.yml` checks upstream daily: a clean merge is
  bumped, pushed, built on Windows and published as a fork release; running
  copies then offer it in Settings > About (one click, sha256, rollback).
  A conflicting merge opens an issue and publishes nothing.
- Pushes to the fork branch also build and publish the current fork version.
- Only x64 is published; ARM copies get no fork update offer.
