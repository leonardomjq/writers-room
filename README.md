# writers-room

**Play a web novel in SillyTavern. You’re the main character.** An AI author writes a chapter at a time. Let the story unfold or step in with a move of your own.

In *The Seventh Noon*, everyone in the city hears the names of the ten strongest survivors. You’re Evan Cross, number seven. Whoever kills you gets your powers. Nobody knows your face, so you figure you’re safe.

Then number ten turns up at your gate and shouts your full name.

[Read chapter one](stories/seventh-noon/chapters/ch01.md) · [See what happens if you threaten her](examples/seventh-noon-ch02-codex.md) · [Try it in SillyTavern](#try-it)

![The Seventh Noon in SillyTavern, from the first page to a choice at the gate and the next chapter in progress](docs/phone.png)

Pick one of the three options or type your own move. You could stay out of sight and tell her Evan lives next door. The author has to decide whether she believes you.

A new chapter takes about **five minutes**. Between big decisions, the room writes ahead while you read. Press **Continue** to take that chapter. Type a move and it throws out the unused chapter, rolls back what happened in it, and writes from your move instead.

## Try it

You need [SillyTavern](https://github.com/SillyTavern/SillyTavern), Python 3.11 or newer, and **one** signed-in tool on the same machine, either [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) or the [Codex CLI](https://github.com/openai/codex). Use macOS, Linux or WSL on Windows. The engine uses only the Python standard library.

Start SillyTavern once so it creates your user folder. Then paste this into Claude Code or Codex.

```text
Clone https://github.com/leonardomjq/writers-room and follow its AGENTS.md to set it up for me.
```

Tell it what you like to read and pick the demo or bring your own premise, character card or lorebook. Once the room starts, refresh SillyTavern and accept the offer to connect. Chapter one is already written for the demo.

Next time, open your agent in the writers-room folder and say **play**. Say **stop** to shut it down. [Manual setup](AGENTS.md#setup-by-hand-setup-could-not-find-sillytavern) · [Phone access](AGENTS.md#my-phone) · [Troubleshooting](AGENTS.md#somethings-wrong)

## Why give a chapter to a second reader?

I played in SillyTavern every night for weeks. Every chapter or two I’d stop to fix something. A character knew a secret I’d never told them, or the story went along with whatever I asked. I wanted to find out what happened next without having to keep the whole world straight myself.

The author keeps a private record of what’s true, what people want and what they’re doing off the page. It plans a few chapters ahead. A writer drafts the chapter, then a fresh reader gets the draft **without the author’s secrets**.

Here’s a line that reader caught when a player went down to talk to the woman at the gate.

> “Your jacket sits wrong in the back,” Evan said.

She’s facing him. She’s also wearing a backpack. How can he see the back of her jacket?

The writer changed the line.

> “Your right hand keeps wanting to go behind your back,” Evan said.

The author checks the result against the story record before you see it. One subscription can handle every role.

[More edits from that chapter](examples/what-the-room-catches.md) · [A different story about a thief who steals memories](examples/small-change-ch01-claude.md) · [How the room works](GUIDE.md)

## While you read

| On the Play bar | What happens |
|---|---|
| **Continue** | Let the story run for another chapter. |
| **1 2 3** | Pick a path at a crossroads. |
| **Type a move** | Decide what you try. Other characters can refuse. |
| **Note** | Ask “Who’s Cal again?”, request shorter chapters, or ask for a rewrite. |
| **Back** | Undo a chapter and its consequences. |
| **Private** | Switch to your own SillyTavern model for a scene. When you return, that model summarizes the facts for the author. |

The default is progression fantasy in plain English. Ask for a different style in a Note. The book view keeps your place and shows a recap when you come back.

**Usage and privacy.** The engine and story files live on your computer. Your chosen providers receive prompts containing story text and your moves. Writing ahead counts toward your plan’s limits, even if you discard the chapter. Private scenes use the connection profile you choose in SillyTavern.

[MIT license](LICENSE) · [Update](AGENTS.md#update) · [Uninstall](AGENTS.md#remove-it)
