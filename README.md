# PhoneCallRecorder

this is call recoreder!!

This tool simulates automatic call transcription and saves short text snippets to `logs/`.

## how it stores data
- a new log file is created every 5 minutes  
  - file name format: `YYYY-MM-DD-HHMM.txt`  
  - example: `2025-09-11-2035.txt`
- each file is an excerpt of what was said during that 5-minute window
- the recorder buffer resets roughly every 15 minutes. old segments may be missing after a reset

## log format
each line:  
`[HH:MM] speaker: message`

example:  
`[20:48] mcproplayer25102510: hello sir, where are you?`

## notes
- timestamps are local time (KST)
- raw output is stored under `logs/` with no cleanup or correction
