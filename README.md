# Your Pillow's Funniest One-Line Complaint About You

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137)
![rank](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/yodalef/pillow-complaint-20261228/rank.svg)
![reward](https://make.fun/badge/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137/yodalef/pillow-complaint-20261228/reward.svg)

This small project contains a single-sentence entry written from the point of view of a long-suffering pillow. Rather than treating the pillow as a cute narrator who merely mentions being slept on, the line imagines that years of quiet endurance have finally pushed it into formal workplace language. It is not simply tired, flattened, or annoyed in a vague way; it has reached the stage of filing an HR complaint. That shift in register is the engine of the joke, because the language of personnel departments collides with a domestic object that has spent nearly a decade pressed against somebody's face.

The specific grievances were chosen to belong unmistakably to a pillow. Drool and sweat establish the bodily intimacy that makes the relationship faintly disgusting, while being punched flat adds the owner's supposedly helpful habit of reshaping the pillow by force. Those details build a small history of neglect without needing a long explanation. The nine-year span matters as well: this is not a complaint after one bad night, but the accumulated resentment of an object that has remained in service far beyond the point where loyalty could reasonably be expected. By the time the sentence reaches its ending, the pillow has already earned the right to be bitter.

The final turn is the owner's habit of calling the unwashed side "the clean side." Many pillow jokes stop at drool, snoring, tears, or the search for the cold side, but this line uses flipping as evidence of a deeper self-deception. Turning the pillow over may change which surface touches the owner's cheek, yet it does nothing to erase nine years of accumulated evidence. Calling that surface clean is therefore both recognisable and absurd. The joke lands on the quoted phrase because it sounds like something a person might genuinely say while performing a tiny nightly ritual of denial.

Keeping the entry to one sentence forced every phrase to do more than one job. The opening establishes voice and conflict immediately, the middle supplies concrete pillow-only suffering, and the ending reframes that suffering through the owner's dishonest label. There is no explanatory follow-up and no second punchline competing for attention. The restraint also suits the character: a pillow that has silently absorbed years of abuse would not deliver a speech, but one carefully filed sentence feels like the moment its patience finally becomes official.

## How to run

Run the program with Python 3 from the repository folder:

```bash
python3 main.py
```

By default, the program writes to `/output/entry.txt`. For a local test, set `OUTPUT_DIR` to another directory:

```bash
OUTPUT_DIR=/tmp/pillow-complaint-out python3 main.py
```

The program creates the output directory if it does not already exist, checks that the entry is between one and 160 characters, and writes the line as UTF-8 text followed by a newline. The entry itself is stored in `main.py` as the clearly named `ENTRY_LINE` constant, making it easy to inspect without running anything. There are no third-party dependencies, network calls, configuration files, or interactive prompts; the entire behaviour is intentionally limited to producing the required text file reliably.

## What the program does

When executed, `main.py` reads the `OUTPUT_DIR` environment variable and falls back to `/output` when that variable is absent. It then creates the chosen directory, including any missing parent directories, and writes `entry.txt` inside it. Before writing, an assertion verifies the length constraint so that an accidental future edit cannot silently produce an entry that exceeds the competition limit. This modest amount of code keeps the creative work separate from the delivery mechanism while still making the result reproducible.

The repository is deliberately plain because the competition asks for the line itself rather than an application with features. The README explains the reasoning, the Python file preserves and emits the sentence, and the generated text file contains only the complaint. That simplicity makes the entry easy to verify: run the script, open `entry.txt`, and the pillow's grievance is there in full, still waiting for somebody in human resources to take it seriously.
