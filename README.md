<p align="center">
  <img src="docs/images/thadam.svg" width="100%" alt="Thadam. 2,10,993 public works. Which ones do you visit first? A trail picks out four dots from a large field. A student prototype, not a government website.">
</p>

<h3 align="center">India's MPs fund lakhs of local works. Nobody can visit them all. Thadam shows where to look first, and why.</h3>

<h2 align="center"><a href="https://thadam-xie2.onrender.com">Try it now: thadam-xie2.onrender.com</a></h2>

<p align="center">Nobody visited lately? Then it's asleep, and takes a minute or two to wake up.</p>

<p align="center">
  <a href="#play-you-are-the-auditor">Play the auditor</a> &nbsp;·&nbsp;
  <a href="#what-it-does">What it does</a> &nbsp;·&nbsp;
  <a href="#run-it">Run it</a> &nbsp;·&nbsp;
  <a href="#good-to-know">Good to know</a>
</p>

Every Member of Parliament can recommend roads, classrooms and water lines for their area, under a scheme called **MPLADS**. The records are public, but there are 2,10,993 of them, worth ₹11,565 crore.

Thadam reads every one, compares it with similar works, and hands an officer a short list with the reasons written in plain words.

**It never says anyone did something wrong. It says "someone should go and check this one."**

![Thadam's home page. The heading reads: Public money, checked work by work.](docs/images/home.png)

## Play: you are the auditor

You have **50 working days**. Pick a plan, then click it to see how you did.

<details>
<summary>💰 <b>"I'll visit the most expensive works first."</b></summary>
<br>

You reach **72 works** and cover **₹28.1 crore** of money at risk. You also made 38 separate trips. Most of your time went on travel.
</details>

<details>
<summary>🚨 <b>"I'll visit the riskiest-looking ones first."</b></summary>
<br>

You reach **94 works**, but cover only **₹3.7 crore**. Many risky works are small ones.
</details>

<details>
<summary>🎲 <b>"I'll pick at random. That's fair."</b></summary>
<br>

Fair, yes. You reach **55 works** and cover **₹0.5 crore**.
</details>

<details>
<summary>🧭 <b>"I'll let Thadam plan my route."</b></summary>
<br>

**100 works, 23 trips, ₹47.1 crore.** 🎉

The trick: once you're at an office, checking a second work there takes far less time than travelling to a new one.
</details>

### Two trick questions

<details>
<summary>🤔 <b>A work cost exactly what was approved. Is that a good sign?</b></summary>
<br>

**It tells you nothing.** In this data, 98.35% of finished works show exactly the same two amounts. One is a copy of the other, so Thadam ignores it, and says so.
</details>

<details>
<summary>👯 <b>Two works have the same description. Is somebody cheating?</b></summary>
<br>

**You can't tell from that.** They might be two halves of one road. Thadam puts them side by side and asks a person to decide.
</details>

## What it does

| | |
|---|---|
| 🔎 **Find** | Checks every work in five ways. When two or more agree that something is unusual, it goes on the list. |
| 🧭 **Act** | Plans the visits: who goes where, on which day, with a printable pack to carry. |
| ✅ **Check** | Shows how well it does, where it is weak, and what people found when they went. |

It also has a map of India, a "look up my area" page for everyone, an assistant you can ask questions, and menus in 10 languages.

![The Visit Plan page. With 50 officer-days, it covers 100 works in 23 office visits.](docs/images/visit-plan.png)

<details>
<summary><b>See the map</b></summary>
<br>

![A heat map of India, coloured by the share of works marked most urgent in each state](docs/images/map.png)
</details>

## Run it

You need two free programs: [Python](https://www.python.org/downloads/) 3.11 or newer, and [Node.js](https://nodejs.org) 18 or newer. When installing Python on Windows, tick **"Add python.exe to PATH"**.

**1. Download it.** On this page click the green **Code** button, then **Download ZIP** (about 140 MB). Unzip it.

**2. Open a terminal in that folder.** On Windows, open the unzipped folder that has `README.md` in it, click the address bar, type `powershell` and press Enter.

**3. Type these lines**, one at a time. The first time takes a few minutes.

<details open>
<summary><b>🪟 Windows</b></summary>
<br>

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-serve.txt
cd frontend
npm install
npm run build
cd ..
.venv\Scripts\python -m uvicorn mplads.api.app:app --app-dir src --port 8020
```
</details>

<details>
<summary><b>🍎 Mac or 🐧 Linux</b></summary>
<br>

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-serve.txt
cd frontend
npm install
npm run build
cd ..
.venv/bin/python -m uvicorn mplads.api.app:app --app-dir src --port 8020
```
</details>

**4. Open http://localhost:8020** 🎉 Keep the terminal open while you use it.

**Next time**, you only need the last line.

<details>
<summary><b>🔑 Signing in</b> (optional)</summary>
<br>

You can look at everything without an account. To record a site visit, use a demo account: **auditor**, password **mplads2026**. Choose **bihar** instead and you'll see only Bihar.
</details>

<details>
<summary><b>🩹 Something isn't working</b></summary>
<br>

- **"python is not recognized":** install Python again and tick "Add python.exe to PATH".
- **The page shows only text like `{"detail":"Not Found"}`:** the `npm run build` step was missed or failed. Run it again, then the last line.
- **"Address already in use":** it's already running in another window, or change `8020` to `8021`.
- **The very first page is slow:** it's getting 2 lakh records ready. After that it's quick.
</details>

## Good to know

- **It is a student project**, made for Smart India Hackathon 2026. It isn't a government website, and nothing in it is an official finding.
- **It finds unusual, not guilty.** Nobody has ever marked which works were a problem, so no computer could honestly claim to detect fraud here.
- **It misses things.** We hid 904 made-up problems in the data. It caught 69% of them.
- **The records stop at 26 May 2026.** Anything newer isn't included.
- **The website forgets.** Anything you record on the [live site](https://thadam-xie2.onrender.com) disappears when it restarts, and it can't read text from photos or documents. Your own copy can read photos: with Python 3.11 or 3.12, run `.venv\Scripts\python -m pip install rapidocr-onnxruntime`.
- **Don't use the demo accounts for real work.** Their password is printed on this page.

<details>
<summary><b>For developers</b></summary>
<br>

Start with the [developer guide](docs/DEVELOPER_GUIDE.md). Then: [every screen explained](docs/SITE_GUIDE_PLAIN_ENGLISH.md), [the models in plain English](docs/MODELS_IN_PLAIN_ENGLISH.md), [what the data really contains](docs/DATA_CONTRACT.md), [putting it online](docs/DEPLOY_RENDER.md).
</details>

<p align="center"><b>Team Morior Invictus</b> · Smart India Hackathon 2026 · Problem statement 26102</p>
