<p align="center">
  <img src="docs/cover.jpg" width="100%" alt="writers-room">
</p>

<p align="center">
  <strong>A <a href="https://github.com/SillyTavern/SillyTavern">SillyTavern</a> extension for playing a web novel as the main character.</strong><br>
  You decide what to do. The other characters have plans of their own.
</p>

<p align="center">
  <a href="https://github.com/leonardomjq/writers-room/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/leonardomjq/writers-room?style=flat-square&amp;label=release&amp;labelColor=202129&amp;color=465c65"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-465c65?style=flat-square&amp;labelColor=202129"></a>
</p>

<p align="center">
  <strong><a href="#try-it">Try&nbsp;it</a></strong> ·
  <a href="#how-it-works">How&nbsp;it&nbsp;works</a> ·
  <a href="#examples">Examples</a>
</p>

Start with a character card, a lorebook or an idea. Type your own moves or keep reading until you have a decision to make. The AI author tracks what changes across chapters. A separate reader checks each draft without seeing the plan.

## Try it

On the computer running SillyTavern, paste this into [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) or [Codex](https://github.com/openai/codex). Either one can run the whole room.

```text
Clone this GitHub repo:
leonardomjq/writers-room
Use AGENTS.md to set it up
for me in SillyTavern.
```

1. **Choose a story.** Ask for [the demo](stories/seventh-noon/chapters/ch01.md) or [bring your own](#bring-your-own-story). Tell the agent what you like to read. It checks your setup, installs the extension and starts the room.
2. **Refresh SillyTavern** and accept the offer to connect. You can close the agent chat once the story opens.
3. **Make a move.** The demo’s first chapter is ready to read. New chapters take a few minutes. Between decisions, the room can write ahead while you read.

Next time, open the writers-room folder in your agent and say **play**. Say **stop** to shut it down.

[Requirements](#requirements-and-model-support) · [Troubleshooting](AGENTS.md#somethings-wrong)

## How it works

The [author](briefs/author-plan.md) tracks what each character wants, what you’ve seen and what’s happening elsewhere. If you turn down a job, someone else can take it. The author works out what that changes as the story advances.

**Who gets to see the plan matters.** A [second author](briefs/second-author.md) sees the secrets and reviews several chapters’ worth of plans at a time. It checks whether rivals are pursuing their own goals and whether the plan makes decisions that belong to you.

The [reader](briefs/reader.md) gets the draft and your reading preferences, with no peek at the plan. The author might know someone is setting you up. The reader can still ask, *Why would she trust me with that already?*

The [writer](briefs/writer.md) revises the scenes that need work. The [author](briefs/author-check.md) checks the result and updates the story files. One model can do all of this in separate sessions.

[Read the design notes](GUIDE.md)

## Playing in SillyTavern

**Continue** opens the next chapter. Type a move instead and the room discards anything it wrote ahead.

**Back** restores the story files to the previous chapter, including the author’s plans. You can try another move.

**Note** lets you ask “Who’s this guy again?” based on what you’ve read. Ask for a rewrite or change a preference, like “Keep the chapters shorter.”

**Private** switches to a model you’ve set up in SillyTavern. Play a scene one message at a time, then tap **Back to the story**. The extension asks that model to pass along just the plot facts, like what you promised someone. Your chosen provider sees the scene.

<details>
<summary>Set up a model for Private scenes</summary>

Save the model as a connection profile under **API Connections** in SillyTavern. If you have several, choose one under **Extensions → writers-room → Private plays on**. Tap **Private** after a chapter to switch over.

</details>

<details>
<summary>Play on your phone</summary>

Ask your agent to [set up phone access](AGENTS.md#my-phone). You can send a move and lock the screen while the room writes. The computer running SillyTavern and writers-room needs to stay awake.

[Phone screenshots](docs/phone.png) · [How reconnecting works](GUIDE.md#send-and-leave)

</details>

## Bring your own story

Give your agent a character card (PNG or JSON), a lorebook (JSON) or a sentence about who you want to play. Here’s a premise you could pair with a favorite card.

> I left her at the altar three years ago. We’re both back in town for the same funeral. I want to play the one who left.

The agent creates a separate story card. Your original card and chat stay intact.

## Examples

- [**The Seventh Noon**](stories/seventh-noon/chapters/ch01.md) · The ten strongest survivors in the city have just been named. You’re number seven. Whoever kills you gets your powers.
- [**The Wrong Pocket**](examples/small-change-ch01-claude.md) · Started with “a city where memories are sold as currency, and I'm a new thief who can steal them”. Claude wrote the chapter and Codex reviewed it.

## Requirements and model support

- macOS, Linux or Windows with WSL
- SillyTavern, opened at least once
- Claude Code or the Codex CLI, signed in with your plan
- Python 3.11 or newer for the engine. Your agent can check for it and help install it.

**OpenRouter and local models.** Running the whole room this way is [experimental](AGENTS.md#the-plain-model-experiment). It needs a strong model with at least 40,000 tokens of context. I’ve played with Claude Code and Codex and haven’t tried a full playthrough on a plain model. Private scenes can use a separate model either way.

**Privacy and usage.** Story files live on your computer. Model providers receive prompts containing story text and your moves. Chapters written ahead count toward your plan’s limits even if you discard them.

[Manual connection](AGENTS.md#setup-by-hand-setup-could-not-find-sillytavern) · [Update](AGENTS.md#update) · [Remove](AGENTS.md#remove-it)

## Contributing

If you try it, I’d love to hear where the story lost you. [Open an issue](https://github.com/leonardomjq/writers-room/issues/new) with the move you made and what happened next. For [setup or play issues](https://github.com/leonardomjq/writers-room/issues/new?template=bug.yml), include your setup and leave out private chats, keys and personal paths.

If you like the project, I’d appreciate a star on [GitHub](https://github.com/leonardomjq/writers-room).

<details>
<summary>For developers · Run the offline checks</summary>

The [engine](engine/) requires Python 3.11+ and uses only the standard library. The [extension](extension/) runs inside SillyTavern. Run the offline checks from the repo root in a regular terminal outside your agent’s sandbox.

```sh
python3 tests/check.py
python3 tests/room.py
```

The first suite checks setup and story state. The second starts a temporary room and exercises it against a scripted model on localhost.

</details>

[MIT license](LICENSE) · Cover adapted from *Interlude* by Ross Tran (RossDraws). Check out his art book [*Symphony*](https://rossdraws.com/collections/symphony). The MIT license excludes the artwork.
