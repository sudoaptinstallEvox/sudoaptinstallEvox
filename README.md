<div align="center">
  <img src="./assets/head/github_banner_readme.gif" width="100%" alt="3vox, cybersecurity enthusiast and software developer">
  <br><br>
  <p><b>I build software from the interface down to the system, then look for ways it breaks.</b></p>
  <p>
    <a href="https://discord.gg/E2pkZacuWy"><img src="https://img.shields.io/badge/Discord-0d4055?style=for-the-badge&logo=discord&logoColor=fbe0bd" alt="Join me on Discord"></a>
    <a href="https://github.com/sudoaptinstallEvox?tab=repositories"><img src="https://img.shields.io/badge/Repositories-c9776b?style=for-the-badge&logo=github&logoColor=white" alt="Browse my repositories"></a>
  </p>
</div>

## The dive

"Full stack" usually stops at the server. I like to keep going down.

<img src="./assets/dive/depth.svg" width="100%" alt="My stack by depth. Surface: HTML, CSS, JavaScript, TypeScript. Twilight: Node.js, Express, PHP, Python. Midnight: Rust, Java, Lua, Linux. Abyss: cybersecurity, OSINT, abuse protection.">

## Platine Bot

An all-in-one Discord bot with its own web dashboard, written in Python with discord.py and aiohttp. The dashboard uses no front-end framework.

**[Read the source](https://github.com/sudoaptinstallEvox/discord-bot)**

| Depth | What's there |
| :-- | :-- |
| **Surface** | Web dashboard with Discord login, in French and English, light or dark |
| **Twilight** | Tickets, levels, economy, giveaways, YouTube and Twitch alerts, custom commands |
| **Midnight** | Server backup and restore, local storage or MongoDB |
| **Abyss** | Anti-raid, anti-nuke, automod, join captcha, honeypot |

<details>
<summary><b>How the anti-nuke thinks</b></summary>
<br>

One deleted channel is housekeeping. Several in a row, from the same account, is an attack. So the bot doesn't judge actions one by one: it reads the audit log and gives each action a weight.

| Action | Weight |
| :-- | :-: |
| Channel, role or emoji deleted, webhook touched, member banned | 2 |
| Member kicked, channel or role created or edited, permissions changed | 1 |

With combo detection on, everything one account does within a minute is added up. At 10 by default, the bot treats it as a critical incident and steps in. Each type of action also has its own limit.

The code is in [`securite/protections/destruction.py`](https://github.com/sudoaptinstallEvox/discord-bot/blob/main/securite/protections/destruction.py).

</details>

<details>
<summary><b>Run it yourself</b></summary>
<br>

You need Python 3.11 or newer.

```bash
git clone https://github.com/sudoaptinstallEvox/discord-bot
cd discord-bot
pip install -r requirements.txt
cp .env.example .env   # add your bot token here
python main.py
```

The intents, owner ID and dashboard settings are covered in the [bot's README](https://github.com/sudoaptinstallEvox/discord-bot#readme).

</details>

Free to use, modify and share with credits kept. Reselling the code is not allowed. Code signed **j6hf**.

## Sonar

A year of my contributions, drawn as the seabed. Redrawn every day by [a small script](./scripts/sonar.py) in this repo.

<img src="./assets/dive/sonar.svg" width="100%" alt="My GitHub contributions over the last year, with streak, repositories, stars and top languages">

## On board

<table>
  <tr>
    <td><b>Languages</b></td>
    <td><img src="https://skillicons.dev/icons?i=python,java,js,ts,php,rust,lua,html,css" alt="Python, Java, JavaScript, TypeScript, PHP, Rust, Lua, HTML, CSS"></td>
  </tr>
  <tr>
    <td><b>Runtime</b></td>
    <td><img src="https://skillicons.dev/icons?i=nodejs,express,docker" alt="Node.js, Express, Docker"></td>
  </tr>
  <tr>
    <td><b>Systems</b></td>
    <td><img src="https://skillicons.dev/icons?i=windows,linux,ubuntu,debian" alt="Windows, Linux, Ubuntu, Debian"></td>
  </tr>
  <tr>
    <td><b>Workshop</b></td>
    <td><img src="https://skillicons.dev/icons?i=vscode,visualstudio,git,github,postman,blender,robloxstudio" alt="VS Code, Visual Studio, Git, GitHub, Postman, Blender, Roblox Studio"></td>
  </tr>
  <tr>
    <td><b>Hosting</b></td>
    <td><img src="https://skillicons.dev/icons?i=cloudflare,vercel,netlify" alt="Cloudflare, Vercel, Netlify"></td>
  </tr>
</table>

## Send a signal

Found a bug in the bot? [Open an issue](https://github.com/sudoaptinstallEvox/discord-bot/issues). For anything else, I'm on [Discord](https://discord.gg/E2pkZacuWy).

<img src="./assets/dive/seabed.svg" width="100%" alt="Designed and built by 3vox">
