<p align="center">
  <img src="docs/cover.jpg" width="100%" alt="writers-room">
</p>

<p align="center">
  <strong>Play a web novel as the main character in <a href="https://github.com/SillyTavern/SillyTavern">SillyTavern</a>.</strong><br>
  Bring a character card, a lorebook or a premise. Claude Code or Codex writes the next chapter.
</p>

<p align="center">
  <a href="https://github.com/leonardomjq/writers-room/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/leonardomjq/writers-room?style=flat-square&amp;label=release&amp;labelColor=202129&amp;color=465c65"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-465c65?style=flat-square&amp;labelColor=202129"></a>
</p>

<p align="center">
  <strong><a href="#try-it">Try&nbsp;it</a></strong> ·
  <a href="stories/seventh-noon/chapters/ch01.md">Chapter&nbsp;one</a> ·
  <a href="#bring-your-own-story">Your&nbsp;story</a> ·
  <a href="#how-it-works">How&nbsp;it&nbsp;works</a>
</p>

## A choice from the demo

In *The Seventh Noon*, everyone in the city just heard the names of the ten strongest survivors. You’re Evan Cross, number seven. Whoever kills you gets your powers.

Nobody knows your face. Then number ten shows up at your gate and calls you by name.

<p align="center">
  <img src="docs/desktop.png" width="560" alt="Ava at the gate in SillyTavern. The player can talk, attack or threaten her. Instead, they’ve typed “I ask her who followed her here.”">
</p>

Pick a number or type your own move. Here’s how chapter two played out in two different runs.

<details>
<summary><strong>Talk to her through the fence</strong></summary>

Evan suspects Ava is hiding something. In the first draft, he tells her why.

> "Your jacket sits wrong in the back," Evan said.

The AI reading the draft pointed out that Ava was facing him and wearing a backpack. The writer changed the line.

> "Your right hand keeps wanting to go behind your back," Evan said.

[See what else the reader caught](examples/what-the-room-catches.md)

</details>

<details>
<summary><strong>Drive her off with a threat</strong></summary>

Ava leaves. The people looking for her still come to your gate.

> Almost half an hour since Ava had called his name.
>
> When he looked north again, five people were walking past the traffic light.
>
> The first had a rifle.

Now you know which way she went. They don’t.

[Read the full chapter](examples/seventh-noon-ch02-codex.md)

</details>

## Try it

Open [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) or [Codex](https://github.com/openai/codex) on the computer where you run SillyTavern. Paste this into the chat.

```text
Clone this GitHub repo:
leonardomjq/writers-room
Use AGENTS.md to set it up
for me in SillyTavern.
```

**Tell your agent what you like to read.** Pick the demo or bring [your own story](#bring-your-own-story). Your agent checks what’s installed, sets up the extension and starts the room. It may ask for permission to install missing software.

**Refresh SillyTavern** and accept the offer to connect. The demo opens on chapter one. Pick a number or type your own move in the Play bar. Each new chapter takes about **five minutes**.

**Next time**, open your agent in the project folder and say **play**. Say **stop** to shut down the room.

<details>
<summary>What do I need on my computer?</summary>

- macOS, Linux or Windows with WSL
- [SillyTavern](https://github.com/SillyTavern/SillyTavern), opened at least once
- Claude Code or the Codex CLI, signed in with your plan. One subscription can cover all the writing and editing.

</details>

[Manual connection](AGENTS.md#setup-by-hand-setup-could-not-find-sillytavern) · [Phone setup](AGENTS.md#my-phone) · [Troubleshooting](AGENTS.md#somethings-wrong) · [Update](AGENTS.md#update) · [Uninstall](AGENTS.md#remove-it)

Reading on your phone? **Star the repo** to find it again when you’re at your computer.

## Bring your own story

### Start with a favorite card

> I left her at the altar three years ago. We’re both back in town for the same funeral. I want to play the one who left.

Ask your agent for a **new story** and give it a SillyTavern character card (PNG or JSON) or a lorebook (JSON). Tell it who you want to play. The agent reads the export and builds a separate story card. Your original chat stays where it is.

### Start with a premise

This one sentence became [The Wrong Pocket](examples/small-change-ch01-claude.md).

> a city where memories are sold as currency, and I'm a new thief who can steal them

Here’s what the author did with it.

> He was looking for a mind with one thing in it.
>
> That was the trick he had worked out in nine days. The gift took whatever sat nearest the top, and he could not choose. So he chose the person instead.

The default style is progression fantasy in plain English. Use **Note** to change it as you play, ask a question or have a chapter rewritten.

## How it works

The author keeps a private record of who knows what, what each person wants and what’s already in motion. It plans a few chapters ahead. A potential ally might want the same power you’re hunting. A group you meant to recruit might join somebody else while you’re away.

Each move starts a fresh author session. The story lives in files, so you can close the setup chat and keep playing in SillyTavern.

The [writer](briefs/writer.md) gets the plan for one chapter. A [fresh reader](briefs/reader.md) checks the draft without access to the author’s secrets. The writer patches individual passages, then the author checks the chapter against the story record and saves what changed.

### At the Play bar

**Continue** opens the next chapter. Between major decisions, the room writes ahead while you read. If you type a move instead, it discards the unused chapter and restores the story to the point where you intervened.

**Back** lets you undo a chapter you’ve already read.

**Private** switches to a SillyTavern connection profile of your choice for a scene. When you return, that model summarizes what happened for the author.

### Privacy and usage

Your story files live on your computer. Your providers receive prompts containing story text and your moves. Writing ahead counts toward your plan’s limits even if you discard the chapter.

[Why the room works this way](GUIDE.md) · [Writing and editing briefs](briefs/) · [Phone screenshots](docs/phone.png)

## Development

The [engine](engine/) requires Python 3.11+ and uses only the standard library. The [extension](extension/) runs inside SillyTavern. Run the offline checks from the repo root in a regular terminal outside your agent’s sandbox.

```sh
python3 tests/check.py
python3 tests/room.py
```

The first suite checks setup and story state. The second starts a temporary room and exercises it against a scripted model on localhost.

[Report a bug](https://github.com/leonardomjq/writers-room/issues/new?template=bug.yml) · [MIT license](LICENSE)

Cover adapted from *Interlude* by Ross Tran (RossDraws). If you like the illustration, check out his art book [*Symphony*](https://rossdraws.com/collections/symphony). The MIT license excludes the artwork.
