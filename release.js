// The two things to change on this site.

// 1. With every new version: its number, date, size and checksum.
//    The download button itself never changes: it always takes WarbandLite_Setup.exe from the newest release.
//    Checksum in PowerShell:  (Get-FileHash WarbandLite_Setup.exe).Hash.ToLower()
window.RELEASE = {
  version: "0.3",
  date: "2026-12-24",
  megabytes: 35,
  sha256: "0cd0deaf9bb7d846bd5fbd6a26ae9b1375855a55c1ca3489ccb3c06bca778b36",

  // 2. Once: where the feedback form sends its mail (formsubmit.co). See README.md.
  feedback: ""
};
