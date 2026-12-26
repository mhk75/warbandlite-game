// The two things to change on this site.

// 1. With every new version: its number, date, size and checksum.
//    The download button itself never changes: it always takes WarlordsOfAlborz_Setup.exe from the newest release.
//    Checksum in PowerShell:  (Get-FileHash WarlordsOfAlborz_Setup.exe).Hash.ToLower()
window.RELEASE = {
  version: "0.4",
  date: "2026-12-26",
  megabytes: 35,
  sha256: "644058fd141822109f7c9a76b962997183b73e28bfdef56fbc81530e37bd2dc5",

  // 2. Once: where the feedback form sends its mail (formsubmit.co). See README.md.
  feedback: ""
};
