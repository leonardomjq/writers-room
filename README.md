<p align="center">
  <img src="docs/cover.jpg" width="100%" alt="writers-room">
</p>

<p align="center">
  <strong>A <a href="https://github.com/SillyTavern/SillyTavern">SillyTavern</a> extension for playing a web novel as the main character.</strong><br>
  You make the big decisions. An AI writers’ room plans, writes and edits each chapter.
</p>

<p align="center">
  <a href="https://github.com/leonardomjq/writers-room/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/leonardomjq/writers-room?style=flat-square&amp;label=release&amp;labelColor=202129&amp;color=465c65"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-465c65?style=flat-square&amp;labelColor=202129"></a>
</p>

<p align="center">
  <strong><a href="#try-it">Try&nbsp;it</a></strong> ·
  <a href="#a-choice-from-the-demo">See&nbsp;it&nbsp;in&nbsp;play</a> ·
  <a href="#how-it-works">How&nbsp;it&nbsp;works</a>
</p>

I wanted that “one more chapter” feeling I get from reading web novels in bed. I also wanted to be the one who gets to say, *Hang on. Before I take that deal, I want to know what she’s getting out of it.*

Start with a character card, a lorebook or an idea. Tell Claude Code or Codex who you want to be and what you like to read. Your first chapter opens in SillyTavern.

Your character handles the little things. You can keep reading until the story stops for a big decision, or step in between chapters and type whatever you want to do.

Before you see a chapter, a fresh AI session reads it with the same questions you might have. *Why would she trust me already? Didn’t we just have this conversation?* The writer can fix those passages and leave the rest alone.

## Read a little first

Here’s the entire premise behind *The Wrong Pocket*.

> a city where memories are sold as currency, and I'm a new thief who can steal them

A few paragraphs in, Kit is looking for someone to rob. This passage comes straight from the finished chapter, with no edits by hand.

> He was looking for a mind with one thing in it.
>
> That was the trick he had worked out in nine days. The gift took whatever sat nearest the top, and he could not choose. So he chose the person instead. A man laughing with friends had a hundred small things near the top. A man chewing on one problem had only the problem.

[Read the full chapter](examples/small-change-ch01-claude.md) · [Try it with your own story](#bring-your-own-story)

## Try it

The demo’s first chapter is ready to read. New chapters take about **five minutes** each, and the room can write ahead while you read.

**Open [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) or [Codex](https://github.com/openai/codex)** on the computer where you use SillyTavern. Either one can do the whole job. You only need one subscription.

Paste this into the chat. Your agent will download the project and run the setup commands for you.

```text
Clone this GitHub repo:
leonardomjq/writers-room
Use AGENTS.md to set it up
for me in SillyTavern.
```

**Pick a story.** When your agent asks, tell it what you like to read and choose [the demo](#a-choice-from-the-demo) or [your own story](#bring-your-own-story). Your agent checks what’s installed, sets up the extension and starts the room. It may ask for permission to install missing software.

**When it’s ready, refresh SillyTavern** and accept the offer to connect. Once the story opens, you can close the setup chat. Use the **Play** bar to keep reading or make a move.

**Next time**, open the writers-room folder in Claude Code or Codex and say **play**. Say **stop** to shut it down.

<details>
<summary>What do I need on my computer?</summary>

- macOS, Linux or Windows with WSL
- [SillyTavern](https://github.com/SillyTavern/SillyTavern), opened at least once
- Claude Code or the Codex CLI, signed in with your plan.

</details>

If you get stuck, tell your agent what you see. You can also ask it to [set up your phone](AGENTS.md#my-phone), [update writers-room](AGENTS.md#update) or [remove it](AGENTS.md#remove-it).

### Can I use my own model?

For a **Private** scene, you can switch to a model you already use in SillyTavern. When you return, it summarizes the scene for the author.

Running **the whole story** through OpenRouter or a local model is experimental. I’ve used Claude Code and Codex for that, and either works on its own. I haven’t played through a story using only OpenRouter or a local model.

If you want to try it, use a strong model with a context window of at least 40,000 tokens. See the [experimental setup instructions](AGENTS.md#the-plain-model-experiment).

## Bring your own story

Give your agent a **character card** (PNG or JSON), a **lorebook** (JSON) or a couple of sentences. Tell it who you want to play. Here’s one way to start with a favorite card.

> I left her at the altar three years ago. We’re both back in town for the same funeral. I want to play the one who left.

Your agent builds a separate story card. Your original chat stays where it is.

I tuned the writing for the progression fantasy I like to read on my phone, with short paragraphs, plain English and a close look at what’s going through the main character’s head. Tell your agent which books you love and what tends to make you put one down.

You can change your mind mid-story. Use **Note** to say “I don’t buy how quickly we started trusting each other” or “Give me shorter chapters from now on.” You can ask for a rewrite or ask who someone is without getting spoilers.

## How it works

I tried putting every chapter through a narrator, a translator, an editor and a reader. Each pass took a little more of the voice out of it. I liked the writing much better when I let one [writer](briefs/writer.md) handle the prose and make its own edits.

The part I still wanted help with was figuring out *what needed fixing*.

Say someone you just met trusts you with a secret. The [author](briefs/author-plan.md) has already planned a few chapters ahead and knows she’s setting you up. But if the chapter gives you no reason to suspect anything, it might just feel like she trusts you way too easily.

So the [reader](briefs/reader.md) gets the chapter without the author’s plans. It sees the story so far and your reading preferences. It can flag a conversation that makes perfect sense to the author and none to you.

In the demo, Ava can see living things as points of light across a river. Here’s what Claude caught while reading its own draft in a fresh session.

> **Draft** · “On the fifth day two people went past you on Canal Street with a cart.”
>
> **After the edit** · “On the fifth day two weak lights went right past you on Canal Street.”

Ava could see the people. How could she see the cart?

The writer edits the lines that need work. The author checks the result against the story so far and adjusts the plan around your move. Other people have plans too. Someone you meant to recruit can join somebody else before you get there.

Claude Code or Codex can do all three jobs. If you have both, you can split them. For *The Wrong Pocket*, Claude wrote and Codex read the draft.

[More edits from the demo](examples/what-the-room-catches.md) · [Why the room works this way](GUIDE.md)

## A choice from the demo

In [*The Seventh Noon*](stories/seventh-noon/chapters/ch01.md), everyone in the city just heard the names of the ten strongest survivors. You’re Evan Cross, number seven. Whoever kills you gets your powers.

You figure nobody can put a face to your name. Then number ten shows up at your gate and shouts your full name.

<p align="center">
  <img src="docs/desktop.png" width="560" alt="Ava at the gate in SillyTavern. The player can talk, attack or threaten her. Instead, they’ve typed “I ask her who followed her here.”">
</p>

Pick a number or type your own move. Here the player asks who followed her. You could try convincing her that Evan lives next door.

<details>
<summary>What happened when a player told her to leave?</summary>

Ava leaves. The people looking for her still come to your gate.

> Almost half an hour since Ava had called his name.
>
> When he looked north again, five people were walking past the traffic light.
>
> The first had a rifle.

Now you know which way she went. They don’t.

[Read the full chapter](examples/seventh-noon-ch02-codex.md)

</details>

### While you read

**Continue** opens the next chapter. If you type a move instead, the room discards any chapter it wrote ahead and restores the story to the point where you intervened.

**Back** lets you undo a chapter you’ve already read.

**Private** switches to a SillyTavern connection profile of your choice for a scene. When you return, that model summarizes what happened for the author.

## Privacy and usage

Your story files live on your computer. Your providers receive prompts containing story text and your moves. Writing ahead counts toward your plan’s limits even if you discard the chapter.

[Writing and editing briefs](briefs/) · [Phone screenshots](docs/phone.png)

<details>
<summary>For developers · Run the offline checks</summary>

The [engine](engine/) requires Python 3.11+ and uses only the standard library. The [extension](extension/) runs inside SillyTavern. Run the offline checks from the repo root in a regular terminal outside your agent’s sandbox.

```sh
python3 tests/check.py
python3 tests/room.py
```

The first suite checks setup and story state. The second starts a temporary room and exercises it against a scripted model on localhost.

</details>

[Manual connection](AGENTS.md#setup-by-hand-setup-could-not-find-sillytavern) · [Troubleshooting](AGENTS.md#somethings-wrong) · [Report a bug](https://github.com/leonardomjq/writers-room/issues/new?template=bug.yml) · [MIT license](LICENSE)

Cover adapted from *Interlude* by Ross Tran (RossDraws). If you like the illustration, check out his art book [*Symphony*](https://rossdraws.com/collections/symphony). The MIT license excludes the artwork.
