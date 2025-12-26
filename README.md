# Santa Tracker

A simple Santa tracker built on top of Google's Santa Tracker backend for my blog.

## Updating the JSON

This is the endpoint for 2025 (even though for some reason the timestamps are stuck in 2019):

```text
https://firebasestorage.googleapis.com/v0/b/santa-api.appspot.com/o/route-2025%2Fsanta_en.json?2021=&alt=media
```

I have included the JSON file for the 2025 Santa route, I dont'know if the timestamps will change for next year, if so you need to change the `JSON_TIMESTAMP_YEAR` constant.
