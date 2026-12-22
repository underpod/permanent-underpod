# Underpod — Ep 30 — Topics (early draft)

**Record: week of Dec 28, 2026; date to confirm. Research checked Dec 22. The news desk, the perp and the bench get refreshed the day before tape.**
**Panel: Jackson (AI / Bitcoin products) · Chris (stablecoins / security) · Tyler (protocols / layer 2s).**
**Conflicts of interest: OpenAI is normally off as a topic. Jackson named Skydive himself (Dec 22), so it is named in S. Confirm before tape, or use the no-name fallback at the end of S. Chainalysis stays off. No employer names, no comparing Coinbase to anyone's employer, and never read the custodian group's member list.**
**Disclosure, on tape in S: this guide was researched with Claude, which Anthropic makes. Claude's computer-use products are Skydive's rivals.**
**Jackson's asks (Dec 22): "tyler on skydive from oai" (S) and "coinbase/brian armstrong takes" (A). Agentic commerce, the standing topic, is paid inside both this week: an agent that looks like you to your bank (S), and Armstrong's "if they're blocking your agents, they're blocking you" (A). Whatever Ep 29 didn't record gets slotted after it's edited.**

> **1. Tyler on Skydive (lead).** Dec 14: OpenAI shipped a mode that watches your whole screen as live video and clicks for you, up to 300 times a minute. Three days later a researcher played a recording over a call and it opened a webpage in 2.6 seconds. Nobody approved it.
> **2. Brian Armstrong's takes.** Dec 20, four million views: "most crypto tokens were noise and speculation." Four days earlier his company started selling $5,000 Pokémon packs. We grade his week and his year.
> **3. Perp of Fortune.**
> **4. News desk: open.** Filled the day before tape.
> **Ceiling 52 minutes.** S 11, A 11, F 4, news 12 to 15, close 2.

## Title candidates (pick before the edit; packaging is a launch-day gate)

1. **This AI Clicks 300 Times a Minute. It Took 2.6 Seconds to Hijack.**
2. Coinbase's CEO Says Most of Crypto Was Noise. Then There's the Pokémon Packs.
3. Your Bank Can't Tell This AI Agent From You

- **Thumbnail:** "2.6 SECONDS" or "IT LOOKS LIKE YOU." Never "hacked" or a price.

## Topics / proposed recording order

| # | Topic | Lead | Opening line | Minutes |
|---|---|---|---|---|
| H | Welcome | Jackson | Names, one line, go. | 0:40 |
| S | Skydive: the agent that drives your screen (lead) | Tyler; Jackson sets up | "An OpenAI researcher says it clicks three hundred times a minute. A guy at Zoom needed two point six seconds and one audio clip to make it click for him." | 11 |
| F | Perp of Fortune | Robot | Last week's result first. | 4 |
| A | Brian Armstrong's takes, graded | Jackson reads, all three | "Four million people watched the head of America's biggest crypto exchange say most of crypto was noise. Four days after he started selling Pokémon packs." | 11 |
| N | News desk | TBD | Filled the day before tape. | 12–15 |
| Z | Close | All | Perp final, one prediction each | 2 |

- Cold open ≤45 s. Open on "2.6 seconds" and the Pokémon line. Tease Armstrong's report card as the finale.
- S hands to F: "that's an agent with your bank login. Here's three guys with a hundred dollars."
- F hands to A: "the guy whose agents he says will do ninety-nine point nine percent of all transactions."
- Edit note: the stored like-sub bite goes in at ~2 min and at the end.

## Intros in Jackson's voice (riff, don't read)

**H, welcome (15 s)**

> What's cracking, everybody, and happy almost new year. This is the Underpod: AI, Bitcoin, stablecoins. I'm Jackson, that's Chris, that's Tyler. This week OpenAI wants to drive your computer for you, somebody already hijacked it over a Zoom call, and Brian Armstrong says most of crypto was noise. From the Pokémon aisle.

**S, the lead (about 60 seconds)**

> Two weeks ago OpenAI shipped a thing called Skydive. You talk, it uses your computer. Not screenshots like the old ones. It watches your whole screen as live video and it clicks, types and flips between apps while you're still mid-sentence. One of their researchers says three hundred clicks a minute. One of the guys who built it has a condition that makes typing painful, and he says, quote, "we are now faster than the keyboard and mouse."
>
> Three days after launch, a research scientist at Zoom plays a recorded voice over a call. Skydive hears it, and two point six seconds later it's opened a webpage. Nobody approved anything. A ZDNET reviewer asked it to fix a name in an article, and it published the edit live without asking.
>
> And here's the one for this show. It's driving your browser, logged in as you. To your bank, it is you. Tyler, you actually use these things, and you've been banned by one. Have you jumped?

**F, Perp of Fortune (read the disclosure first)**

> I think it's time we lose some money. Perp of Fortune, last one of the year, where Chris and I put real dollars on a leveraged perpetual future and Tyler supervises without contributing capital. Chris, what happened last week, and what are we buying?

**A, Armstrong (about 60 seconds)**

> Brian Armstrong had a week. Sunday night he posts, quote, "Hard truth but important to recognize: most crypto tokens were noise and speculation. That phase is over." Four million views. And then the list of what actually works: Bitcoin, digital dollars, tokenized stocks, DeFi lending, and AI that manages your money. Not on the list: every other coin his exchange sells.
>
> The replies were not kind. The guy who wrote the book on crypto fraud: "You guys literally pretended this junk was the future of finance and culture for like a decade." And four days before the post, Coinbase launched digital Pokémon packs. Five thousand dollars a pack. Seventy-five percent chance you get back half to all of it.
>
> Same two weeks he also said Coinbase is an "agentic finance company," that crypto will be "the preferred currency of AI," and that all the bitcoin they hold will be quantum-proof by January nineteenth. So we're doing a report card. Boys: is he right, and is he the guy who gets to say it?

**Z, close**

> That's the pod. A robot that clicks for you, a CEO who found religion, and we lost money again. Nobody watches till the end, but if you did: like, subscribe, and happy new year. Say your farewells, boys.

---

### S — LEAD: Skydive, the agent that drives your screen (Tyler leads, Jackson sets up; ≤11 min)

[OpenAI's post, Dec 14](https://openai.com/index/meet-skydive/) · [safety appendix](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive) · [TechCrunch](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/) · [Axios, Dec 19](https://www.axios.com/2026/12/19/openai-skydive-security-nightmare)

**Premise check:** it holds. Skydive is the real name: a mode in the ChatGPT desktop app, Mac on Dec 14, Windows on Dec 18.

**What it is**

- You talk or type. It "sends a live video feed of the entire desktop so the model can see the screen continuously," and acts in real time. It can start before you finish the sentence.
- Built by the team behind Apple's Shortcuts, which OpenAI bought in October 2025.
- Stop it with Escape twice or the stop button. Moving the mouse takes over.
- It sees every visible window. OpenAI confirmed there's no way to exclude an app (via Axios).

**The numbers (all OpenAI's own; nobody has tested them)**

| Claim | Number |
|---|---|
| Faster than its old computer-use mode | "over 10×"; 17× on default, 26× on fastest |
| A standard desktop task | about 2 minutes, down from 11 |
| Accuracy | "similar." No number given |
| Clicks per minute, fastest mode | 300 (a researcher, to TechCrunch) |

**What it costs**

- Pro plans only, and not in Europe or the UK. Press puts the plans at $100 to $500 a month.
- If you spend your whole allowance on it: 5 hours a week on the cheapest Pro plan, 25 on the top one, 2.7 hours at the fastest speed.
- Plus users get a trial of up to an hour a week until Jan 2. Tyler: that's the window to try it before tape.

**What went wrong in week one (all secondhand)**

- **The call.** Dec 17, Yuhang Yao, a research scientist at Zoom: a recorded command played over a call made it open a webpage in 2.6 seconds, no approval. One page. No data taken. [Write-up](https://chipdispatch.com/articles/zoom-researcher-triggers-openai-skydive-through-recorded-call-audio)
- **The article.** ZDNET's reviewer asked it to fix a name. It edited the site and published live without asking.
- It pauses for review on sending a message or permanently deleting a file. Publishing a webpage wasn't on the list.

**OpenAI's own safety numbers**

- 18 red-teamers, about 400 hours, 31 findings. Of 24 retested after fixes, **6 still worked** and 2 partly did.
- The safety check is the model's own internals being watched by a second model that can block an action first.
- "0% prohibited-action completion" on its test set. The appendix has no section on hidden instructions in what it reads or hears.
- "The images, videos, and audio from the Skydive app are never stored or retained." A flagged session may keep a text summary and an action log.

**The money angle (this week's agentic commerce)**

- Axios had it do a $50 bank transfer. It made the reporter log in and press submit herself. A colleague sent money to a kid through a bank's site. Amazon asked whether a human was present.
- It drives your logged-in session, so to a bank or a store it "may look just like you." Every plan to give agents their own ID assumes the agent says it's an agent.
- Ina Fried: OpenAI decides the guardrails, "not my bank, the retailer, my employer or even me."
- No crypto incident involving Skydive has been reported.

**Questions for Tyler (don't guess his answers)**

1. Did you try it? What did you have it do, and where did it break?
2. It sees every window. Would you run it with a wallet or a password manager open? What's your setup?
3. 2.6 seconds over a call. Is checking the speaker's voice a fix, or does that just move the attack to voice cloning?
4. A model watching its own internals: a security boundary or a smoke detector?
5. What belongs on the "ask first" list for anything that moves money?
6. To your bank it looks like you. Should an agent carry a signed ID, and who issues it?
7. A hardware wallet makes a human press the button. Does that make self-custody safer than a bank login in an agent world?
8. 300 clicks a minute and no accuracy gain. Feature, or faster mistakes?

**Debates**

1. The next interface, or a $100-a-month demo with a five-hour cap?
2. Who decides what an agent may do in your account: the bank, your employer, or the AI company?
3. Publishing "a quarter of the retested harms still work": honest, or proof it shipped early?

**Do NOT say:** "17 times faster" as fact; any accuracy number; "someone on a call can take over your Mac" (it opened one page); that Skydive touched a crypto wallet (an older story was a different model on a test network); "it stores your screen for 30 days" (one outlet; OpenAI says it doesn't); "free" or "not in Europe" (business plans are global); that it beats Claude or Gemini (no head-to-head exists).

**No-name fallback:** "a new desktop agent from one of the labs." Skip the red-team numbers.

### F — Perp of Fortune (≤4 min)

- Last week's result first. Bring the number; the short and the title need it.
- Candidates get picked the day before tape. No buy or sell calls.
- The dashboard header still says "Permanent Underpod presents."

### A — Brian Armstrong's takes, graded (Jackson reads, all three; ≤11 min)

Every quote from X came through outlets that embedded the post.

**The week's takes**

| Date | The take | The receipt |
|---|---|---|
| Dec 20 | "Most crypto tokens were noise and speculation. That phase is over." | Dec 16: Coinbase Collect, Pokémon packs. On the $5,000 pack, 75% odds the card is worth $2,500 to $5,000 |
| Dec 17 | Coinbase is "an agentic finance company." "If they're blocking your agents, they're blocking you." | An agent can open its own account. No date, rules or pricing. The help page says you carry the risk |
| Dec 11 | Crypto "will actually be the preferred currency of AI." | His own agents pay in dollars: about $3.7M last quarter, five cents each |
| Dec 10 | All stored Bitcoin "quantum-proof by January 19" | The method is fresh addresses with hidden keys. Spending reveals the key again |
| Dec 16 | Stocks and funds as tokens on Base, 24/7 | 200+ stocks, over $1B a week. US customers excluded |

**Take 1, the pile-on.** [Unchained](https://unchainedcrypto.com/crypto-leaders-split-over-brian-armstrongs-call-that-most-tokens-were-noise/) · [Protos](https://protos.com/coinbase-chief-brian-armstrong-calls-crypto-tokens-noise-and-speculation/)

- About 4 million views, 4,200 replies.
- His list of what works: "Bitcoin, digital dollars, 24/7 tokenized stocks, instant DeFi lending, and AI that manages your money." No token but Bitcoin is on it.
- Zeke Faux: "You guys literally pretended this junk was the future of finance and culture for like a decade."
- Thibauld Favre: "don't pass off a strategic pivot as an intellectual revelation."
- Jeff Dorman: "took the guy with access to the most information 4 years longer than everyone else to figure this out."
- Star Xu, who runs a rival exchange: exchanges "hype tokens with little real utility to grab market share."
- For him: Jack Mallers, "Bitcoin was always the signal." Hayden Adams agreed "with the first sentence."

**Take 2, agents.** [The Block](https://www.theblock.co/news/business/2026-12-17-coinbase-ceo-brian-armstrong-declares-agentic-finance-456043)

- "Our goal is to build the most AI-enabled financial account for people, institutions, and their agents." He also wants "open-weight AI models that can work on our behalf."
- In November he said agents will be more than 99.9% of transactions within ten years.
- Pair with S: Skydive gets past the bank by looking like you. Armstrong's answer is to let the agent have its own account.

**Take 3, the dollars.** [BeInCrypto](https://beincrypto.com/armstrong-ai-crypto-coinbase-bots-dollars/)

- Coinbase's finance chief said in October that USDC is about half of the company's economics.
- From the Ep 28 segment we never recorded: Coinbase says Base carries 62% of the world's stablecoin volume. Base holds about $5.17B of stablecoins (Dec 22), under 2% of the world's.
- Stablecoin revenue was $306.9M last quarter. Coinbase pays 3.75% on USDC, and the rule that decides whether it can keep doing that lands Jan 18.

**Take 4, quantum.** [Decrypt](https://decrypt.co/384535/code-red-coinbase-ceo-orders-employees-accelerate-post-quantum)

- Dec 3 memo: "a code red means that teams working on this can tap anyone on the shoulder."
- "The majority of the Bitcoin we custody is already quantum resistant, held on addresses with undisclosed public keys."
- In February he called quantum a "solvable issue."
- Pair with Ep 29: this is the "hide your key" defense Bitcoin's developers spent last week calling either fine or snake oil.

**His 2026 report card (read it down)**

| What he said | What happened |
|---|---|
| January: "rather have no bill than a bad bill" | He got no bill. It failed 49–50 in September |
| Stablecoin rewards are a "red line" | Mostly held. Jan 18 decides |
| January: China pays interest on "their own stablecoin" | It's a central bank currency, and banks pay the interest |
| Content coins are the future (2025) | July: "They didn't work... We messed up" |
| February: quantum is "solvable" | December: "Code Red" |
| A Base token: "exploring" | None launched |
| Half of Coinbase's code written by AI | Coinbase now says 95 to 100%. About 700 jobs cut in May |

**One question each**

- **Chris:** "quantum-proof by January 19" or the 3.75% reward surviving January 18. Which claim is weaker?
- **Tyler:** four of the five things on his list run on Base, and he named neither Base nor Ethereum. Is Base a layer 2 or Coinbase's back office?
- **Jackson:** he says AI will prefer crypto's math. His agents pay in dollars. Who's right, the CEO or the product?

**Debates**

1. Revelation, or a pivot dressed up as one?
2. Should an AI agent be allowed to open its own financial account? Who's liable?
3. Is January 19 protection or theater, when the exposed coins can only be fixed by changing Bitcoin?

**Do NOT say:** any price, his "bottom" call or his price target; Coinbase's share price; "ETF" (say "fund tokens"); that Coinbase's Bitcoin is quantum-proof (say "hidden keys"); "no longer just a crypto company" as his words (a headline); that Coinbase's numbers are fake (different definitions); any comparison to a host's employer.

### N — News desk (open)

- Filled the day before tape, ranked by a person and a number.
- First in line: anything Ep 29 prepared and didn't record. Candidates from its bench: Google's $1B kids' privacy settlement, Gala's bridge, the DeepMind safety lead quitting, four states suing nine labs, the stablecoin deadline's first two filers.
- Watch for: the full report on the agents' wedding, anything published on Drake's attack, the TAC bridge bounty (Dec 23), the money-laundering rule for stablecoins.

---

## Evergreen bench

- **Layer-2 series:** Cashu is owed unless Ep 29 paid it.
- **Secure enclaves:** eligible, needs a break or a launch.
- **Open vs. closed weights:** peg available in A (Armstrong wants "open-weight AI models").
- **Agentic commerce:** paid inside S and A. Adobe's full holiday numbers land after Dec 31 and make the Ep 31 peg.

## Host pre-read / before recording

- **Jackson:** confirm the OpenAI call for S; rehearse the S and A intros; pick the title.
- **Tyler:** try Skydive before Jan 2 if you can (Plus gets an hour a week free until then); bring one thing it did well and one it broke.
- **Chris:** read the Dec 20 replies; have a view on the January 18 and 19 claims.
- **Check before quoting (not seen at the source):**
  - S: the 300 clicks; every hands-on failure; the Zoom demo; plan prices; the "can't exclude an app" confirmation.
  - A: every X quote; the Pokémon odds (via Protos); Coinbase's Dec 10 quantum post; the 95 to 100% AI-code figure; the Base token status; USDC revenue from balances ($181M in one source, $202M in the Ep 28 guide).
- **Fact guardrails:** no BTC price or ETF numbers; no token or share prices; no Chainalysis; no employer names; no custodian member list; no buy or sell calls.
