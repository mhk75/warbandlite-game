# Warband Lite: the web page

The page people download the game from and send feedback through: https://mhk75.github.io/warbandlite-game/
(Persian: https://mhk75.github.io/warbandlite-game/fa/)

## Putting it online, once

1. On GitHub make a new **public** repository called `warbandlite-game`, empty (no README).
2. In this folder: `git remote add origin https://github.com/mhk75/warbandlite-game.git`, then `git push -u origin main`.
3. In the repository: **Settings > Pages > Deploy from a branch**, branch `main`, folder `/ (root)`, Save.
4. **Releases > Create a new release**: tag `v0.3`, attach `WarbandLite_Setup.exe`, Publish.
   The file must have exactly that name: the download button takes it from the newest release.

## The feedback form, once

The form goes to your mail through [formsubmit.co](https://formsubmit.co), which needs no account.

1. In `release.js` put your email address in `feedback`, commit and push.
2. Open the page, send yourself a test. formsubmit.co writes to you: click its confirmation link.
3. That mail also gives you a random name for your address. Put it in `feedback` in place of the
   address and push again, so that nobody can read your address on the page.

## A new version of the game

1. A new release with the new `WarbandLite_Setup.exe`.
2. In `release.js`: version, date, megabytes and checksum. Commit and push.

## Changing the words or pictures

- Every word, English and Persian, is in `tools/build.py`; the layout is in `tools/page.html` and `style.css`.
  After a change run `python tools/build.py`: it writes `index.html` and `fa/index.html`. Do not edit those two by hand.
- The pictures and the film come from the game itself: `Assets/Editor/SitePictures.cs` in the game's own repository.
