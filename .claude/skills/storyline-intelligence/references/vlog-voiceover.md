# Vlog voiceover mode

Turn a real day into a voiceover script that fits the footage and sounds like the user.

**The rule that matters most:** the voiceover says what the clip cannot show. If viewers can see coffee being poured, "I made coffee" wastes the line. Say why it was needed, what was on the user's mind, or what they did not know was coming.

## 1. Work out what you have

| They give you | Do this |
|---|---|
| **One rough cut** (clips already in order) | Best case. Transcribe it, pull stills, note where each clip starts and ends, and write to those times |
| **Separate clips** | Run `scripts/clip_overview.py OUT_DIR CLIP...`, look at each sheet, and transcribe any clip with talking. Propose an order |
| **A description of the day** | Write from that, estimate each clip's length, and add a list of clips needed |
| **Plus a creator's vlog they love** | Study its voiceover first (section 3), then write the user's |

If there are many clips, suggest exporting one rough cut from their editor and sending that. It is a single upload, and the lines can fit exactly.

Listen before writing. Where the user already talks in a clip and it is worth keeping, leave that stretch free of voiceover.

## 2. Find the story in the day

Look for one thread that ties the clips together: a goal, a question, a feeling that changed, or a deadline. "What I did today" is a list; "the day I nearly gave up on 5am" is a story.

You need three things clips rarely show. Ask for whatever is missing, in one short message:
1. How did the day feel, and did that change?
2. What went wrong, surprised you, or made you laugh?
3. What should viewers feel or take away at the end?

If the user wants a draft straight away, write it and mark the gaps like `[how did you feel here?]`. Never fill them with invented feelings or events, because this is presented as the user's real life.

Choose a shape from the Storyline Bank when one fits, or from `story-toolkit.md`. Quiet days often suit a mosaic: small moments held by one feeling, with no forced drama.

## 3. Study a voiceover they admire

Transcribe it and give the full breakdown as usual, including the voiceover section. Look at how the voiceover is built:
- **Opening:** mid-thought, a confession, a question, a scene?
- **Who it talks to:** a friend, itself, the camera?
- **Tense and distance:** as it happens, or looking back?
- **Rhythm:** sentence length, words per minute, where it goes quiet
- **Words against pictures:** does it explain, contrast, joke, or reveal what is hidden?
- **Thread and ending:** what ties it together and how it closes

Then apply the approach to the user's day. Borrow the build, not the sentences, catchphrases or personal stories. It should sound like the user talking, not like that creator.

## 4. Sound like the user

Look for a "Voice Notes" document in the Storyline Bank, then the Creator Profile. If there is neither, ask for an old voiceover or a voice note, transcribe it, and note their usual phrases, sentence length, humour and pace. Offer to save this as "Voice Notes" beside the profile. Without a sample, write plainly and say the voice is a first guess.

Write for the ear: short sentences, contractions, one idea per line. Use slang or pidgin only as the user does.

## 5. Write the script

Lead with one line on the thread, then everything in a single table:

| Time | Clip | Beat | Voiceover | Sound and text |
|---|---|---|---|---|

- **First 3 seconds:** open on the most interesting moment or thought, not "hey guys, welcome back".
- **Leave gaps.** Mark at least one stretch as `(no voiceover)` so music or real sound can carry it. Constant talking tires people.
- **Pace:** allow about 2.3 spoken words per second, or the user's measured pace.
- **Ending:** return to the opening thought, changed by the day.

Save the table to a file and run `scripts/check_timing.py SCRIPT.md [words_per_second]`. Shorten any line marked TOO LONG before showing the script.

After the table, give:
1. **Clean read:** the voiceover alone, with line breaks where they should breathe, ready to record from.
2. **Two other opening lines.**
3. **Missing clips:** easy shots that would help, only if there are gaps.
4. **Privacy check:** anything in the footage to blur or cut, such as other people's faces, a workplace, school or hospital, names, addresses, or screens.

For a long video, group the table into chapters, and suggest which stretch would work alone as a short.

## 6. After recording

If the user sends the recorded voiceover, transcribe it, compare its timings with the clips, and say which lines run over, where to trim, and which clip to hold longer.

## Example of the difference

| Clip | Narrates the picture | Adds to it |
|---|---|---|
| Packing a bag at night | "I'm packing my bag for tomorrow." | "Packing tonight, because morning me cannot be trusted." |
| Walking into the gym | "So I got to the gym." | "I sat outside for ten minutes first. We don't need to discuss it." |

(Invented lines, to show the technique only.)
