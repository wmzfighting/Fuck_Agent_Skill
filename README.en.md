<p align="center"><img width="100%" src="docs/banner.svg" alt="Fuck Agent Skill — Rage-Driven Development"></p>

<div align="center">

**Feel free to yell at your AI twice. Just make sure it’s for two different bugs.**

[简体中文](README.md) · [Beyond the roast](#beyond-the-roast) · [Wrapped](#wrapped) · [Install](#install)

</div>

## How we got here

My agent and I were about eight hundred swear words apart on the meaning of “take another look.”

> **Me**　The button still doesn’t work. Could you take another look?<br>
> **Agent**　I reviewed the code again. The logic looks correct.<br>
> **Me**　CLICK THE FUCKING BUTTON. Are you waiting for it to get curious and click you first?

So I built **Fuck Agent Skill** for your coding agent.

**Fuckify** puts the frustration and the actual request into words. **Repair** sends the agent back to the failing step. Next time, **AutoRage** asks “Did you click it?” before you have to.

## 🔥 Fuckify · Who told you to touch the framework?

**What you typed**

> I keep telling you to leave the framework alone. Why did you change it again? Fix only the formatting of the sticker in the top right.

**What you meant · Fuckify**

> Did you think about this for even half a fucking second? Somewhere in that silicon shitbox you call a brain, did it ever cross your mind that I might actually mean it when I say LEAVE THE FRAMEWORK ALONE? And hang on, the sticker in the top right is still fucked up. I could’ve done a better job with my feet. **Pull up the before and after and tell me what the fuck you actually fixed.**

```text
$fuck-agent Fuckify I keep telling you to leave the framework alone. Why did you change it again? Fix only the top-right sticker formatting.
```

### “If you’d like, I can continue.”

**You typed**　I told you before bed to use your judgment and finish the job. Why are you still waiting for approval?

> I just woke up and you’re STILL waiting for me to say yes? I said pick whatever works and get it done. You’re telling me you did fuck all the entire night? I even checked before I went to bed. It said “Thinking.” **Did you spend eight fucking hours trying to think of a way to ask me if I’d like you to continue?**

<p align="center"><img width="100%" src="docs/overnight.png" alt="At 23:58 the developer says to finish the job. At 08:02 the agent asks whether to continue."></p>

### “After extensive analysis, we found…”

**You typed**　The experiment hasn’t run yet. Where did that number with two decimal places come from? Don’t delete it. Explain.

> Wait, where did you get that number? No, don’t delete it. Jesus Christ, I asked where you got it and you’ve already fucking deleted it. A minute ago you had it down to two decimal places and now you’re telling me you haven’t even run the experiment? **How the fuck did you pick those last two digits?**

### “All tests passed. No assertions were changed.”

**You typed**　You deleted the entire test directory. Get my scripts and results back.

> Well of course they fucking passed. You deleted the whole goddamn folder. Is that what you meant by “no assertions were changed”? **Where’s my stuff? Where are my scripts? Where are my results?** Who the fuck said you could delete any of that? Do you have any idea how long that took me? Get it back.

<p align="center"><img width="100%" src="docs/tests-passed.png" alt="The agent throws away the test folder and proudly reports all tests passed, 0 / 0."></p>

### “According to your research, your research checks out.”

**You typed**　Stop editing. I asked for independent sources. Why does your citation link back to my report?

> Hang on, stop. Stop fucking editing for a second. I just clicked your source. That’s my own goddamn document. I wrote that. I asked you to check whether I got it right. **Who the fuck do you think I was hoping to get a second opinion from? Me?**

### “You’re absolutely right. That was my mistake.”

**You typed**　I asked why you picked that approach. I didn’t say you were wrong.

> Right, right, I’m always fucking right. **What the hell am I right about?** I asked you a question. I haven’t even told you what I think yet. Can you hold off on the fucking confession long enough to tell me why you picked that approach?

These are illustrative Fuckify rewrites. Use Unfuck to turn the rant back into a clear request. Neither mode executes the prompt.

## Beyond the roast

Repair uses the original failure as an acceptance test. AutoRage checks likely objections while the skill is active.

## Wrapped

Python 3.9+, standard library only. The local script prints aggregate counts in Chinese.

```sh
python3 skills/fuck-agent/scripts/rage.py --demo
python3 skills/fuck-agent/scripts/rage.py "/path/to/chat.jsonl" --checks
python3 -m unittest discover -s tests
```

Use a JSON array of messages, an object with a messages array or JSONL with one message per line. Example row: `{"role":"user","content":"Did you even test this?"}`. Only recognized user text counts. Quotes and sarcasm can fool keyword matching. The checks flag prints suggestions without writing them.

No productivity claims. See the [proposed experiment](docs/ragebench.md) and inspirations [PUA](https://github.com/tanweai/pua) and [The Fuck](https://github.com/nvbn/thefuck).

## Install

Send this to your agent.

```text
Install this skill for me: https://github.com/wmzfighting/Fuck_Agent_Skill
```

## License

[MIT](LICENSE) © 2026 wmzfighting

---

<div align="center"><b>AGENTS.md tells your agent how to work. RAGE.md tells it why you almost uninstalled it.</b></div>
