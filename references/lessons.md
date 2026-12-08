# Lessons learned the hard way

Add a line whenever a mistake costs time (and in the project's hand-off).

## Shell and git
- Shell heredocs and inline scripts mangle backslashes and quotes: write such files with the editor tools. A failed
  scripted write can empty an uncommitted file.
- Stopping processes by name pattern can kill your own shell: use the PID.
- `git stash` without `-u` leaves new files that then land in another pull request.
- A guard that deletes the merged branch also closes a pull request stacked on it: retarget first.
- On Windows, files differing only in letter case (`Thing.tsx`, `thing.ts`) resolve to each other.
- Scripted edits can switch line endings: check the diff.

## Build and test
- Run the formatter on the whole solution or workspace, as CI does.
- A service registered only in the web host breaks the background workers: start every host once.
- Generated artifacts (API client, bundled code) must be regenerated and committed with the change.
- Rewriting a hand-formatted JSON file reformats all of it: edit it as text.
- Two types with the same name in different modules silently collide in a generated API schema.
- Browser `fetch` called as a method of another object throws "Illegal invocation"; fakes in tests do not.
- A mutation run on a build that did not compile proves nothing.

## Docs and design
- Quote Mermaid labels containing punctuation.
- Verify security snippets in docs with an executable test.
- Generate indexes from the source instead of typing them.
