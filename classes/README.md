# Classes (engineering-tutor)

One folder per class, e.g. `classes/ME-340/`, holding `profile.md` (exam style) and `bucket.md`
(Missed Bucket). These are small and get committed so progress survives between sessions.
Put course PDFs in `classes/<course>/materials/` (gitignored).

## Using it next semester

### Option A: Claude app / claude.ai (easiest, works on phone)
1. Once: Settings → Capabilities → Skills → upload `engineering-tutor.zip`
   (in this repo at `classes/engineering-tutor.zip`). Turn it on.
2. For each class, create a **Project** named after the class (e.g. "ME 340 Heat Transfer").
3. Upload to the project: past exams (most important), practice exams, lecture notes, homework,
   recitation problems, textbook chapters.
4. Open a chat in that project and type **start**.
5. After grading/drills, Claude prints the updated `bucket.md`: replace the project's `bucket.md` with it.

### Option B: Claude Code in this repo
Type `/engineering-tutor start ME-340`; materials go in `classes/ME-340/materials/`.

## Commands
| Say | What happens |
|---|---|
| `start` | Confirms what it read, summarizes your past exams, builds the course profile |
| `practice exam` / `practice exam 2` / `practice exam convection` | New exam in your professor's style, timed, no hints |
| *(upload your work)* | Graded with partial credit, every mistake labeled, full worked solution |
| `bucket` | Your Missed Bucket, weakest to strongest |
| `drill` | One problem at a time from your weakest topics; 3 right in a row = mastered |
| `explain [topic]` | Simple version, then your notes' version, worked example, traps, check question |
| `predict` | Most likely topics on the next exam + what to study first if short on time |
| `ready?` | Honest verdict on whether you're ready |
| `formula sheet` | Draft of your allowed formula sheet, from your materials |

Practice only: it won't do graded homework, quizzes or exams for you.
